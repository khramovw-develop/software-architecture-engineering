"""Run individual outbox and consumer processes against the VM lab broker."""

from contextlib import closing
import sqlite3
import subprocess
import sys

from order_saga import Phase, advance
from worker import COMMANDS, REPLIES, STEP, redis


def prepare(db, role, operations, aggregate):
    with db:
        db.execute("CREATE TABLE outbox (id TEXT PRIMARY KEY)")
        db.execute("CREATE TABLE inbox (id TEXT PRIMARY KEY)")
        if aggregate:
            db.execute("CREATE TABLE progress (id TEXT PRIMARY KEY, version INTEGER, remaining INTEGER)")
            db.execute("INSERT INTO progress VALUES ('order-1', 0, ?)", (len(operations),))
        if role == "order":
            phase, _ = advance(Phase.WAITING_FOR_STOCK, "stock_reserved")
            phase, command = advance(phase, "delivery_unavailable")
            assert command == "release_stock"
            db.execute("CREATE TABLE phase (id TEXT PRIMARY KEY, name TEXT)")
            db.executemany("INSERT INTO phase VALUES (?, ?)", ((op, phase.name) for op in (["order-1"] if aggregate else operations)))
            db.executemany("INSERT INTO outbox VALUES (?)", ((op,) for op in operations))
        else:
            db.execute("CREATE TABLE reservation (id TEXT PRIMARY KEY)")
            db.executemany("INSERT INTO reservation VALUES (?)", ((op,) for op in (["order-1"] if aggregate else operations)))


def publish(db, role, crash):
    destination = COMMANDS if role == "order" else REPLIES
    while True:
        with db:
            db.execute("BEGIN IMMEDIATE")
            head = db.execute("SELECT id FROM outbox ORDER BY rowid LIMIT 1").fetchone()
            if head is None:
                return
            (operation,) = head
            redis("XADD", destination, "*", "id", operation)
            if crash:
                print(f"{role}: relay stopped after XADD and before outbox deletion", flush=True)
                if crash == "publish-hold":
                    sys.stdin.readline()
                sys.exit(42)
            assert db.execute("DELETE FROM outbox WHERE id=?", (operation,)).rowcount == 1
        print(f"{role}: outbox delivered {operation}")


AGGREGATE_OPERATIONS = tuple(f"{STEP}:{i}" for i in range(1, 5))


class SequenceGap(ValueError):
    pass


def advance_aggregate(db, role, operation):
    if operation not in AGGREGATE_OPERATIONS:
        raise ValueError(f"Unknown operation for order-1: {operation}")
    sequence = AGGREGATE_OPERATIONS.index(operation) + 1
    updated = db.execute(
        "UPDATE progress SET version=?, remaining=remaining-1 "
        "WHERE id='order-1' AND version=? AND remaining>0 RETURNING remaining",
        (sequence, sequence - 1),
    ).fetchone()
    if updated is None:
        raise SequenceGap(f"Unexpected sequence {sequence} for order-1")
    (remaining,) = updated
    if role == "stock":
        if remaining == 0:
            assert db.execute("DELETE FROM reservation WHERE id='order-1'").rowcount == 1
        db.execute("INSERT INTO outbox VALUES (?)", (operation,))
    elif remaining == 0:
        (name,) = db.execute("SELECT name FROM phase WHERE id='order-1'").fetchone()
        phase, command = advance(Phase[name], "stock_released")
        assert phase is Phase.CANCELLED and command is None
        db.execute("UPDATE phase SET name=? WHERE id='order-1'", (phase.name,))


def check_gap(db, role, operation):
    try:
        with db:
            db.execute("INSERT INTO inbox VALUES (?)", (operation,))
            advance_aggregate(db, role, operation)
    except SequenceGap as error:
        assert str(error) == "Unexpected sequence 2 for order-1"
    else:
        raise AssertionError("Accepted a command ahead of its predecessor")
    assert db.execute("SELECT version FROM progress").fetchone() == (0,)
    assert db.execute("SELECT count(*) FROM inbox").fetchone() == (0,)
    print(f"{role}: sequence gap rejected and inbox rolled back")


def check_foreign_operation(db, role):
    operation = "order-2:release-stock:1"
    try:
        apply(db, role, ["id", operation], aggregate=True)
    except ValueError as error:
        assert str(error) == f"Unknown operation for order-1: {operation}"
    else:
        raise AssertionError("Accepted an operation for a different aggregate")
    assert db.execute("SELECT version, remaining FROM progress").fetchall() == [(0, 4)]
    assert db.execute("SELECT count(*) FROM inbox").fetchone() == (0,)
    print(f"{role}: wrong business ID rejected, aggregate and inbox unchanged")


def verify_incomplete(db, role):
    assert db.execute("SELECT version, remaining FROM progress").fetchall() == [(2, 2)]
    if role == "order":
        assert db.execute("SELECT name FROM phase").fetchall() == [("RELEASING_STOCK",)]
    else:
        assert db.execute("SELECT id FROM reservation").fetchall() == [("order-1",)]
    print(f"{role}: step 2 committed; terminal effect withheld")


def consume(db, role, reclaim, crash, aggregate):
    stream = COMMANDS if role == "stock" else REPLIES
    if reclaim:
        _, entries, deleted = redis("XAUTOCLAIM", stream, role, "recovery", 0, "0-0")
        assert not deleted and len(entries) == 1
    else:
        count = 1 if crash else 20
        data = redis("XREADGROUP", "GROUP", role, "consumer", "COUNT", count, "STREAMS", stream, ">")
        entries = data[0][1] if data else []
    for message, fields in entries:
        first = apply(db, role, fields, aggregate)
        if crash:
            assert first
            print(f"{role}: inbox and effect committed before XACK", flush=True)
            sys.exit(42)
        assert redis("XACK", stream, role, message) == 1
        print(f"{role}: {'first delivery' if first else 'duplicate suppressed'}")


def apply(db, role, fields, aggregate):
    field, operation = fields
    assert field == "id"
    with db:
        first = db.execute("INSERT OR IGNORE INTO inbox VALUES (?)", (operation,)).rowcount
        if first and aggregate:
            advance_aggregate(db, role, operation)
        elif first and role == "stock":
            assert db.execute("DELETE FROM reservation WHERE id=?", (operation,)).rowcount == 1
            db.execute("INSERT INTO outbox VALUES (?)", (operation,))
        elif first:
            phase = Phase[db.execute("SELECT name FROM phase WHERE id=?", (operation,)).fetchone()[0]]
            phase, command = advance(phase, "stock_released")
            assert phase is Phase.CANCELLED and command is None
            db.execute("UPDATE phase SET name=? WHERE id=?", (phase.name, operation))
    return first


def consumer_step(db, role, action):
    stream = COMMANDS if role == "stock" else REPLIES
    first = action == "hold-head"
    consumer = "head" if first else "later"
    count = 2 if first else 1
    cursor = "0" if action == "retry-gap" else ">"
    data = redis("XREADGROUP", "GROUP", role, consumer, "COUNT", count, "STREAMS", stream, cursor)
    entries = data[0][1]
    expected = [f"{STEP}:1"] * 2 if first else [f"{STEP}:2"]
    assert [fields[1] for _, fields in entries] == expected
    if first:
        print(f"{role}: head delivered and held", flush=True)
        assert sys.stdin.readline() == "apply\n"
    for message, fields in entries:
        try:
            applied = apply(db, role, fields, aggregate=True)
        except SequenceGap:
            if action != "defer-gap":
                raise
            pending = redis("XPENDING", stream, role, message, message, 1)
            assert pending[0][:2] == [message, consumer]
            assert db.execute("SELECT version FROM progress").fetchone() == (0,)
            assert db.execute("SELECT count(*) FROM inbox").fetchone() == (0,)
            print(f"{role}: step 2 deferred without XACK, still pending", flush=True)
            continue
        if action == "defer-gap":
            raise AssertionError("Gap unexpectedly applied")
        assert redis("XACK", stream, role, message) == 1
        print(f"{role}: {fields[1]} {'applied' if applied else 'duplicate'}", flush=True)


def interleave(role):
    def command(action):
        return [sys.executable, __file__, action, *sys.argv[2:]]

    with subprocess.Popen(command("hold-head"), stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True) as head:
        try:
            assert "head delivered and held" in head.stdout.readline()
            subprocess.run(command("defer-gap"), check=True, timeout=15)
            output, _ = head.communicate("apply\n", timeout=10)
            assert head.returncode == 0, output
            print(output, end="", flush=True)
            subprocess.run(command("retry-gap"), check=True, timeout=15)
        finally:
            if head.poll() is None:
                head.kill()


def verify(db, role, operations, aggregate):
    assert db.execute("SELECT id FROM inbox ORDER BY rowid").fetchall() == [(op,) for op in operations]
    assert db.execute("SELECT count(*) FROM outbox").fetchone() == (0,)
    if aggregate:
        assert db.execute("SELECT id, version, remaining FROM progress").fetchall() == [("order-1", len(operations), 0)]
    if role == "order":
        assert db.execute("SELECT id, name FROM phase ORDER BY rowid").fetchall() == [
            (op, "CANCELLED") for op in (["order-1"] if aggregate else operations)
        ]
    else:
        assert db.execute("SELECT count(*) FROM reservation").fetchone() == (0,)
    for stream, group in ((COMMANDS, "stock"), (REPLIES, "order")):
        entries = redis("XRANGE", stream, "-", "+")
        assert [fields for _, fields in entries] == [["id", op] for op in [operations[0], *operations]]
        assert redis("XPENDING", stream, group)[0] == 0
        (info,) = redis("XINFO", "GROUPS", stream)
        assert dict(zip(info[::2], info[1::2]))["lag"] == 0
    print(f"{role}: {len(operations)} committed operations; stream order verified; outbox, pending and lag all zero")


def compete(path, role):
    def command(action):
        return [sys.executable, __file__, action, *sys.argv[2:]]

    with subprocess.Popen(command("publish-hold"), stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True) as first:
        try:
            assert "after XADD" in first.stdout.readline()
            with closing(sqlite3.connect(path, timeout=0)) as probe:
                try:
                    probe.execute("BEGIN IMMEDIATE")
                except sqlite3.OperationalError as error:
                    assert error.sqlite_errorcode == sqlite3.SQLITE_BUSY
                else:
                    raise AssertionError("Second writer took the frontier lock")
            print(f"{role}: competing writer observed SQLITE_BUSY", flush=True)
            with subprocess.Popen(command("publish")) as second:
                try:
                    first.kill()
                    assert first.wait(timeout=5) == -9
                    subprocess.run(command("publish"), check=True, timeout=15)
                    assert second.wait(timeout=15) == 0
                finally:
                    if second.poll() is None:
                        second.kill()
        finally:
            if first.poll() is None:
                first.kill()


if __name__ == "__main__":
    action, _, _, path, role, *options = sys.argv[1:]
    aggregate = options == ["aggregate"]
    operations = list(AGGREGATE_OPERATIONS) if options else [STEP]
    with closing(sqlite3.connect(path)) as db:
        if action == "prepare":
            prepare(db, role, operations, aggregate)
        elif action in ("publish", "publish-crash", "publish-hold"):
            publish(db, role, action if action != "publish" else None)
        elif action in ("consume", "reclaim", "consume-crash"):
            consume(db, role, action == "reclaim", action == "consume-crash", aggregate)
        elif action == "verify":
            verify(db, role, operations, aggregate)
        elif action == "check-gap":
            check_gap(db, role, operations[1])
        elif action in ("hold-head", "defer-gap", "retry-gap"):
            consumer_step(db, role, action)
        elif action == "interleave":
            interleave(role)
        elif action == "check-foreign":
            check_foreign_operation(db, role)
        elif action == "verify-incomplete":
            verify_incomplete(db, role)
        elif action == "compete":
            compete(path, role)
        else:
            raise ValueError(action)

"""Finite-order Saga experiment; run roles in separate Linux guests."""

from contextlib import closing
import os
from pathlib import Path
import socket
import sqlite3
import sys

from order_saga import Phase, advance


HOST = sys.argv[2]
PORT = int(sys.argv[3])
COMMANDS = "stock.commands"
REPLIES = "order.replies"
STEP = "order-1:release-stock"


def decode(stream):
    line = stream.readline()
    if not line.endswith(b"\r\n"):
        raise ConnectionError("Incomplete Redis response")
    kind, body = line[:1], line[1:-2]
    if kind == b"+":
        return body.decode()
    if kind == b"-":
        raise RuntimeError(body.decode())
    if kind == b":":
        return int(body)
    size = int(body)
    if size == -1:
        return None
    if kind == b"*":
        return [decode(stream) for _ in range(size)]
    if kind == b"$":
        data = stream.read(size)
        if len(data) != size or stream.read(2) != b"\r\n":
            raise ConnectionError("Incomplete Redis string")
        return data.decode()
    raise ValueError("Unexpected Redis response type")


def redis(*parts):
    payload = [f"*{len(parts)}\r\n".encode()]
    for part in parts:
        value = str(part).encode()
        payload.extend((f"${len(value)}\r\n".encode(), value, b"\r\n"))
    with socket.create_connection((HOST, PORT), timeout=4) as connection:
        connection.sendall(b"".join(payload))
        with connection.makefile("rb") as stream:
            return decode(stream)


def order(db, mode):
    if mode in ("publish", "replay"):
        redis("XGROUP", "CREATE", COMMANDS, "stock", "0", "MKSTREAM")
        redis("XGROUP", "CREATE", REPLIES, "order", "0", "MKSTREAM")
    if mode == "publish":
        with db:
            db.execute("CREATE TABLE phase (name TEXT)")
            db.execute("CREATE TABLE outbox (id TEXT PRIMARY KEY)")
            phase, _ = advance(Phase.WAITING_FOR_STOCK, "stock_reserved")
            phase, command = advance(phase, "delivery_unavailable")
            assert command == "release_stock"
            db.execute("INSERT INTO phase VALUES (?)", (phase.name,))
            db.execute("INSERT INTO outbox VALUES (?)", (STEP,))
    if mode in ("publish", "replay"):
        (operation,) = db.execute("SELECT id FROM outbox").fetchone()
        redis("XADD", COMMANDS, "*", "id", operation)
        print(f"order: {mode} release, phase RELEASING_STOCK", flush=True)
    else:
        reply = redis("XREADGROUP", "GROUP", "order", "order-1", "COUNT", 1, "STREAMS", REPLIES, ">")
        (message, fields), = reply[0][1]
        assert fields == ["id", STEP]
        with db:
            phase = Phase[db.execute("SELECT name FROM phase").fetchone()[0]]
            phase, command = advance(phase, "stock_released")
            assert phase is Phase.CANCELLED and command is None
            db.execute("UPDATE phase SET name=?", (phase.name,))
            assert db.execute("DELETE FROM outbox WHERE id=?", (STEP,)).rowcount == 1
        assert redis("XACK", REPLIES, "order", message) == 1
        assert redis("XPENDING", COMMANDS, "stock")[0] == 0
        assert redis("XPENDING", REPLIES, "order")[0] == 0
        print("order: CANCELLED; both pending lists empty", flush=True)


def stock(db, mode):
    if mode == "crash":
        with db:
            db.execute("CREATE TABLE reservation (id TEXT PRIMARY KEY)")
            db.execute("INSERT INTO reservation VALUES ('order-1')")
            db.execute("CREATE TABLE applied (id TEXT PRIMARY KEY)")
        reply = redis("XREADGROUP", "GROUP", "stock", "before-crash", "COUNT", 1, "STREAMS", COMMANDS, ">")
        (message, fields), = reply[0][1]
    elif mode == "redeliver":
        reply = redis("XREADGROUP", "GROUP", "stock", "after-restart", "COUNT", 1, "STREAMS", COMMANDS, ">")
        (message, fields), = reply[0][1]
    else:
        assert redis("XPENDING", COMMANDS, "stock")[0] == 1
        _, entries, deleted = redis("XAUTOCLAIM", COMMANDS, "stock", "after-restart", 0, "0-0", "COUNT", 1)
        assert not deleted
        (message, fields), = entries
    assert fields == ["id", STEP]
    with db:
        first = db.execute("INSERT OR IGNORE INTO applied VALUES (?)", (STEP,)).rowcount
        if first:
            assert db.execute("DELETE FROM reservation WHERE id='order-1'").rowcount == 1
    if mode == "crash":
        assert first == 1
        print("stock: effect committed, exits without XACK", flush=True)
        os._exit(42)
    assert first == 0
    assert db.execute("SELECT count(*) FROM applied").fetchone() == (1,)
    assert db.execute("SELECT count(*) FROM reservation").fetchone() == (0,)
    redis("XADD", REPLIES, "*", "id", STEP)
    assert redis("XACK", COMMANDS, "stock", message) == 1
    print(f"stock: {mode}; one effect and no reservation", flush=True)


if __name__ == "__main__":
    mode, _, _, state = sys.argv[1:]
    if mode == "verify-primary":
        assert redis("ROLE")[0] == "master"
        print("guest: promoted endpoint accepts primary role")
        sys.exit(0)
    actions = {"publish": order, "finish": order, "crash": stock, "reclaim": stock, "replay": order, "redeliver": stock}
    with closing(sqlite3.connect(Path(state))) as database:
        actions[mode](database, mode)

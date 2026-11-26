"""Exercise the loopback stand using fixed-rate HTTP arrivals."""

import argparse
import concurrent.futures
import json
import math
import platform
import sqlite3
import subprocess
import sys
import tempfile
import time
from contextlib import ExitStack, closing
from pathlib import Path
from http.client import HTTPConnection, HTTPException

from qa_stand import connect, initialize


STAND = Path(__file__).with_name("qa_stand.py")
RATE = 20


def start(stack, mode, root, *options):
    process = subprocess.Popen(
        [sys.executable, str(STAND), mode, str(root), *options],
        stdout=subprocess.PIPE, text=True,
    )
    stack.callback(process.stdout.close)
    stack.callback(stop, process)
    return process


def stop(process):
    if process.poll() is None:
        process.kill()
    process.wait(timeout=5)


def request(url, path, principal="load", data=None):
    body = json.dumps(data).encode() if data is not None else None
    port = int(url.rsplit(":", 1)[1])
    with closing(HTTPConnection("127.0.0.1", port, timeout=4)) as connection:
        connection.request("POST" if body is not None else "GET", path, body,
                           {"X-QA-Principal": principal})
        with connection.getresponse() as response:
            return response.status, json.load(response)


def save(url, id_, title):
    started = time.monotonic()
    for attempt in range(3):
        try:
            status, body = request(url, "/versions", data={"id": id_, "title": title})
        except (OSError, HTTPException):
            if attempt == 2:
                raise
            time.sleep(0.05 * (attempt + 1))
            continue
        if status == 201:
            return body["committed_at"]
        if status == 200 and attempt:
            # The first response was lost; use the start as a conservative latency bound.
            return started
        raise AssertionError(f"Write {id_}: {status}")


def visibility(url, id_, committed_at, timeout=60):
    deadline = committed_at + timeout
    while time.monotonic() <= deadline:
        try:
            status, body = request(url, f"/search?id={id_}")
        except (OSError, HTTPException):
            time.sleep(0.05)
            continue
        if status == 200 and body["results"] == [{"id": id_, "title": f"doc-{id_}", "snippet": f"doc-{id_}"}]:
            return time.monotonic() - committed_at
        time.sleep(0.05)
    raise AssertionError(f"Revision {id_} not visible by deadline")


def produce(pool, url, first, duration):
    started = time.monotonic()
    futures = []
    for offset in range(duration * RATE):
        scheduled = started + offset / RATE
        time.sleep(max(0, scheduled - time.monotonic()))
        id_ = first + offset
        futures.append((id_, pool.submit(save, url, id_, f"doc-{id_}")))
    return futures


def steady(url, seconds):
    with concurrent.futures.ThreadPoolExecutor(16) as writes, concurrent.futures.ThreadPoolExecutor(32) as reads:
        started = time.monotonic()
        samples = []
        for offset in range(seconds * RATE):
            time.sleep(max(0, started + offset / RATE - time.monotonic()))
            id_ = offset + 1
            saved = writes.submit(save, url, id_, f"doc-{id_}")
            samples.append(reads.submit(observe_saved, url, id_, saved))
        ordered = sorted(future.result() for future in samples)
    p99 = ordered[math.ceil(len(ordered) * 0.99) - 1]
    if p99 > 60:
        raise AssertionError(f"QA-01 p99 exceeds 60 s: {p99}")
    return {"seconds": seconds, "offered": len(ordered), "visible": len(ordered),
            "p99_seconds": round(p99, 6), "max_seconds": round(ordered[-1], 6)}


def observe_saved(url, id_, saved):
    return visibility(url, id_, saved.result())


def counts(root):
    with closing(connect(root, "documents")) as documents, closing(connect(root, "index")) as index:
        return (
            *documents.execute(
                "SELECT (SELECT count(*) FROM versions), (SELECT count(*) FROM outbox)"
            ).fetchone(),
            index.execute("SELECT count(*) FROM hits").fetchone()[0],
        )


def recover(stack, root, url, outage, followup):
    failing = start(stack, "pause-after-commit", root)
    save(url, 0, "seed")
    if not failing.stdout.readline().startswith("projection committed"):
        raise AssertionError("Indexer did not reach interruption point")
    stop(failing)

    with concurrent.futures.ThreadPoolExecutor(16) as writes:
        arrivals = produce(writes, url, 1, outage)
        for _, future in arrivals:
            future.result()
        expected = 1 + outage * RATE
        if counts(root) != (expected, expected, 1):
            raise AssertionError("Unexpected durable state before restart")
        restarted_at = time.monotonic()
        worker = start(stack, "indexer", root)
        with concurrent.futures.ThreadPoolExecutor(1) as coordinator:
            follow = coordinator.submit(produce, writes, url, expected, followup)
            deadline = restarted_at + 300
            while True:
                versions, pending, indexed = counts(root)
                if pending == 0 and versions > expected and versions == indexed:
                    break
                if time.monotonic() >= deadline or worker.poll() is not None:
                    raise AssertionError("Failed to catch up")
                time.sleep(0.02)
            caught_up = time.monotonic() - restarted_at
            for _, future in follow.result():
                future.result()
        total = expected + followup * RATE
        while counts(root) != (total, 0, total):
            if time.monotonic() >= deadline:
                raise AssertionError("Failed final reconciliation")
            time.sleep(0.02)
    with closing(connect(root, "documents")) as documents, closing(connect(root, "index")) as index:
        expected_rows = documents.execute("SELECT id,title FROM versions ORDER BY id").fetchall()
        observed_rows = index.execute("SELECT id,title FROM hits ORDER BY id").fetchall()
        if expected_rows != observed_rows:
            raise AssertionError("Index differs from committed versions")
    return {"outage_seconds": outage, "pending_before_restart": expected,
            "continued_seconds": followup, "catchup_seconds": round(caught_up, 6),
            "reconciled": total, "lost": 0}


def authorize(stack, root, url):
    start(stack, "indexer", root)
    save(url, 0, "Private title")
    deadline = time.monotonic() + 5
    while request(url, "/search?id=0", "alice") != (
        200, {"results": [{"id": 0, "title": "Private title", "snippet": "Private title"}], "count": 1}
    ):
        if time.monotonic() > deadline:
            raise AssertionError("Allowed document did not become visible")
        time.sleep(0.02)
    empty = (200, {"results": [], "count": 0})
    if request(url, "/search?id=0", "bob") != empty:
        raise AssertionError("Unprivileged principal received data")
    with closing(connect(root, "policy")) as db, db:
        db.execute("DELETE FROM grants WHERE principal='alice' AND id=0")
    if counts(root)[2] != 1 or request(url, "/search?id=0", "alice") != empty:
        raise AssertionError("Revoked access leaked stale index data")
    with closing(connect(root, "policy")) as db, db:
        db.execute("ALTER TABLE grants RENAME TO unavailable_grants")
    if request(url, "/search?id=0", "alice") != (503, {}):
        raise AssertionError("Policy failure did not fail closed")
    return {"allowed": 200, "other_principal": "empty", "revoked": "empty",
            "policy_failure": 503, "stale_index_rows": 1}


def restore(stack, root, url):
    committed = save(url, 1, "doc-1")
    # Start the restored index from an empty projection. The source snapshot
    # still contains the unacknowledged event because no indexer has run.
    restored = root / "restored"
    restored.mkdir()
    initialize(restored)
    for name in ("documents", "policy"):
        with closing(connect(root, name)) as source, closing(connect(restored, name)) as target:
            source.backup(target)
            if target.execute("PRAGMA integrity_check").fetchall() != [("ok",)]:
                raise AssertionError(f"Integrity check failed for {name}")
    save(url, 2, "doc-2")

    restarted_at = time.monotonic()
    worker = start(stack, "indexer", restored)
    api = start(stack, "api", restored)
    restored_url = f"http://127.0.0.1:{int(api.stdout.readline())}"
    visibility(restored_url, 1, committed, timeout=10)
    deadline = restarted_at + 10
    while counts(restored) != (1, 0, 1):
        if time.monotonic() >= deadline or worker.poll() is not None:
            raise AssertionError("Restored outbox did not drain")
        time.sleep(0.02)
    if request(restored_url, "/search?id=2") != (200, {"results": [], "count": 0}):
        raise AssertionError("Post-snapshot revision unexpectedly restored")
    return {"recovered": 1, "after_snapshot_absent": 1,
            "ready_seconds": round(time.monotonic() - restarted_at, 6)}



def run(case, args):
    with tempfile.TemporaryDirectory() as directory, ExitStack() as stack:
        root = Path(directory)
        initialize(root)
        with closing(connect(root, "policy")) as db, db:
            db.execute("INSERT INTO grants VALUES ('load', -1)")
        api = start(stack, "api", root)
        url = f"http://127.0.0.1:{int(api.stdout.readline())}"
        if case == "qa01":
            options = ["--poll-seconds", str(args.poll_seconds)]
            if args.measure_indexer:
                options.append("--measure")
            indexer = start(stack, "indexer", root, *options)
            if args.measure_indexer and indexer.stdout.readline().strip() != "metrics ready":
                raise RuntimeError("Indexer metrics did not start")
            result = steady(url, args.steady)
            result["poll_seconds"] = args.poll_seconds
            if args.measure_indexer:
                deadline = time.monotonic() + 5
                while counts(root)[1]:
                    if time.monotonic() >= deadline or indexer.poll() is not None:
                        raise RuntimeError("Measured indexer did not flush the outbox")
                    time.sleep(0.02)
                indexer.terminate()
                if indexer.wait(timeout=5) != 0:
                    raise RuntimeError("Measured indexer did not stop cleanly")
                metrics = json.loads(indexer.stdout.readline())
                if metrics["revisions"] != result["offered"]:
                    raise RuntimeError("Indexer measurement is missing revisions")
                result["indexer"] = metrics
            return result
        if case == "qa02":
            return recover(stack, root, url, args.outage, args.followup)
        if case == "restore":
            return restore(stack, root, url)
        return authorize(stack, root, url)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", choices=["qa01", "qa02", "qa03", "restore", "all"], default="all", nargs="?")
    parser.add_argument("--steady", type=int, default=1800)
    parser.add_argument("--outage", type=int, default=600)
    parser.add_argument("--followup", type=int, default=300)
    parser.add_argument("--poll-seconds", type=float, default=0.02, help="idle index polling interval for qa01")
    parser.add_argument("--measure-indexer", action="store_true", help="report process CPU and query counts for qa01")
    args = parser.parse_args()
    if not math.isfinite(args.poll_seconds) or args.poll_seconds <= 0:
        parser.error("poll interval must be finite and positive")
    if min(args.steady, args.outage, args.followup) <= 0:
        parser.error("durations must be positive")
    print(json.dumps({"python": platform.python_version(), "sqlite": sqlite3.sqlite_version,
                      "platform": platform.platform()}), flush=True)
    for case in ("qa03", "restore", "qa02", "qa01") if args.case == "all" else (args.case,):
        print(json.dumps({case: run(case, args)}), flush=True)

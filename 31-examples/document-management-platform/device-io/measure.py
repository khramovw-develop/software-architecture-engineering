import argparse
import json
import re
import sys
import plistlib
import subprocess
import tempfile
import time
from contextlib import ExitStack, closing
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from run_qa import connect, counts, initialize, start, steady

ROOT = Path(__file__).parent
SECONDS = 7


def device(identifier):
    nodes = plistlib.loads(subprocess.check_output(
        ["ioreg", "-a", "-r", "-c", "IOBlockStorageDriver", "-l"]
    ))
    (driver,) = [
        node for node in nodes if any(
            child.get("BSD Name") == identifier for child in node.get("IORegistryEntryChildren", [])
        )
    ]
    counters = driver["Statistics"]
    return [counters[key] for key in ("Bytes (Read)", "Bytes (Write)", "Operations (Read)", "Operations (Write)")]


def process(pid):
    return json.loads(subprocess.check_output([ROOT / "proc_io", str(pid)]))


def run(interval, work_dir, identifier):
    with tempfile.TemporaryDirectory(dir=work_dir) as work, ExitStack() as stack:
        path = Path(work)
        initialize(path)
        with closing(connect(path, "policy")) as db, db:
            db.execute("INSERT INTO grants VALUES ('load', -1)")
        api = start(stack, "api", path)
        url = f"http://127.0.0.1:{int(api.stdout.readline())}"
        indexer = start(stack, "indexer", path, "--poll-seconds", str(interval or 0.02), "--measure")
        assert indexer.stdout.readline().strip() == "metrics ready"

        def snapshot():
            return {"device": device(identifier), "indexer": process(indexer.pid), "api": process(api.pid)}

        before = snapshot()
        started = time.monotonic()
        if interval is None:
            time.sleep(SECONDS)
            report = {}
        else:
            report = steady(url, SECONDS)
            deadline = time.monotonic() + 5
            while counts(path)[1]:
                if time.monotonic() >= deadline:
                    raise RuntimeError("outbox did not drain")
                time.sleep(0.02)
            assert counts(path) == (140, 0, 140)
        after = snapshot()
        elapsed = round(time.monotonic() - started, 3)
        time.sleep(SECONDS)
        tail = snapshot()
        deltas = {name: [y - x for x, y in zip(values, after[name])]
                  for name, values in before.items()}
        tail_deltas = {name: [y - x for x, y in zip(values, tail[name])]
                       for name, values in after.items()}
        if any(value < 0 for window in (deltas, tail_deltas)
               for values in window.values() for value in values):
            raise RuntimeError("An I/O counter decreased during the measurement")
        print(json.dumps({"device_id": identifier, "interval": interval, "elapsed": elapsed, **report, **deltas, "idle_tail_seconds": SECONDS, "idle_tail": tail_deltas}), flush=True)



def disk_info(path):
    return plistlib.loads(subprocess.check_output(["diskutil", "info", "-plist", str(path)]))


def physical_disk(path):
    filesystem = subprocess.check_output(["df", "-P", str(path)], text=True)
    volume = filesystem.splitlines()[-1].split()[0]
    if not volume.startswith("/dev/disk"):
        raise ValueError(f"{path}: expected a locally mounted block device")
    info = disk_info(volume)
    stores = info.get("APFSPhysicalStores")
    if stores:
        if len(stores) != 1:
            raise ValueError(f"{path}: expected a single APFS physical store")
        info = disk_info(stores[0]["APFSPhysicalStore"])
    return info.get("ParentWholeDisk") or info["DeviceIdentifier"]


def main():
    parser = argparse.ArgumentParser(description="Measure QA-01 on a dedicated macOS SSD")
    parser.add_argument("--work-dir", type=Path, required=True)
    parser.add_argument("--device", required=True, help="Physical BSD disk name, e.g. disk4")
    parser.add_argument("--check", action="store_true", help="Validate the device without running QA")
    args = parser.parse_args()
    try:
        work_dir = args.work_dir.resolve(strict=True)
        if not work_dir.is_dir() or not re.fullmatch(r"disk[0-9]+", args.device):
            raise ValueError("Expected an existing directory and a whole-disk identifier")
        if physical_disk(work_dir) != args.device:
            raise ValueError("Work directory does not reside on the specified physical device")
        if args.device in {physical_disk("/"), physical_disk(ROOT)}:
            raise ValueError("Work device must differ from the system and project devices")
        device(args.device)
    except (KeyError, ValueError, OSError, subprocess.CalledProcessError) as error:
        parser.error(str(error))

    if args.check:
        print(json.dumps({"device": args.device, "work_dir": str(work_dir)}))
        return
    if not (ROOT / "proc_io").is_file():
        parser.error("Compile proc_io.c first")
    for interval in (None, 0.02, 0.20, 0.20, 0.02, None):
        run(interval, work_dir, args.device)


if __name__ == "__main__":
    main()

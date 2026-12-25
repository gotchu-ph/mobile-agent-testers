"""Wait for an incoming call banner and tap its Accept control.

Usage: python3 scripts/android/watch_call.py [--timeout 100]

Polls the current uiautomator tree for a node labelled "Accept call" (both apps set
accessibilityLabel="Accept call" on the answer button), taps its centre and exits 0.
Prints one JSON line. Exits 2 on timeout. --timeout is capped at 100 seconds so a
single call never waits longer than the ring window.
"""
import argparse
import json
import re
import subprocess
import sys
import time
import xml.etree.ElementTree as ET

MAX_TIMEOUT = 100.0
ACCEPT_LABEL = "Accept call"


def accept_bounds(xml):
    """Return [x1, y1, x2, y2] of the Accept call node, or None."""
    idx = xml.find("<")
    if idx < 0:
        return None
    try:
        root = ET.fromstring(xml[idx:])
    except ET.ParseError:
        return None
    for node in root.iter("node"):
        text = " ".join((node.get("text") or "").split())
        desc = " ".join((node.get("content-desc") or "").split())
        if text != ACCEPT_LABEL and desc != ACCEPT_LABEL:
            continue
        nums = re.findall(r"-?\d+", node.get("bounds") or "")
        if len(nums) != 4:
            continue
        x1, y1, x2, y2 = map(int, nums)
        if x2 > x1 and y2 > y1:
            return [x1, y1, x2, y2]
    return None


def centre(bounds):
    return ((bounds[0] + bounds[2]) // 2, (bounds[1] + bounds[3]) // 2)


def adb(*args, timeout=15):
    try:
        r = subprocess.run(["adb", *args], capture_output=True, timeout=timeout)
        return r.stdout.decode("utf-8", "replace")
    except (subprocess.TimeoutExpired, OSError):
        return ""


def dump():
    adb("shell", "uiautomator", "dump", "/data/local/tmp/ui.xml")
    return adb("exec-out", "cat", "/data/local/tmp/ui.xml")


def watch(timeout, interval, dump_fn=dump, tap_fn=None):
    start = time.monotonic()
    deadline = start + timeout
    if tap_fn is None:
        def tap_fn(x, y):
            adb("shell", "input", "tap", str(x), str(y))

    while True:
        bounds = accept_bounds(dump_fn())
        if bounds:
            x, y = centre(bounds)
            tap_fn(x, y)
            return {
                "accepted": True,
                "bounds": bounds,
                "centre": [x, y],
                "elapsed": round(time.monotonic() - start, 1),
            }
        if time.monotonic() >= deadline:
            return {"accepted": False, "elapsed": round(time.monotonic() - start, 1)}
        time.sleep(min(interval, max(0.05, deadline - time.monotonic())))


def main(argv=None):
    parser = argparse.ArgumentParser(description="Tap the incoming call Accept control.")
    parser.add_argument("--timeout", type=float, default=MAX_TIMEOUT)
    parser.add_argument("--interval", type=float, default=0.5)
    args = parser.parse_args(argv)
    timeout = min(max(args.timeout, 0.1), MAX_TIMEOUT)
    result = watch(timeout, max(args.interval, 0.1))
    print(json.dumps(result))
    return 0 if result["accepted"] else 2


if __name__ == "__main__":
    raise SystemExit(main())

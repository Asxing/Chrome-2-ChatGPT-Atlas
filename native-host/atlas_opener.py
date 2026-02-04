#!/usr/bin/env python3
import datetime
import json
import struct
import subprocess
import sys

APP_NAME = "ChatGPT Atlas"
APP_BUNDLE_ID = "com.openai.atlas"
LOG_PATH = "/tmp/atlas_opener.log"

def log(message):
    try:
        ts = datetime.datetime.utcnow().isoformat(timespec="seconds") + "Z"
        with open(LOG_PATH, "a", encoding="utf-8") as f:
            f.write(f"[{ts}] {message}\n")
    except Exception:
        pass


def read_message():
    raw_len = sys.stdin.buffer.read(4)
    if not raw_len:
        log("read_message: no length (EOF)")
        return None
    if len(raw_len) < 4:
        log(f"read_message: short length bytes={len(raw_len)}")
        return None
    msg_len = struct.unpack("<I", raw_len)[0]
    data = sys.stdin.buffer.read(msg_len)
    if not data:
        log("read_message: no data")
        return None
    try:
        decoded = data.decode("utf-8")
        log(f"read_message: len={msg_len} data={decoded!r}")
        return json.loads(decoded)
    except Exception:
        log("read_message: invalid_json")
        return {"error": "invalid_json"}


def send_message(message):
    encoded = json.dumps(message).encode("utf-8")
    sys.stdout.buffer.write(struct.pack("<I", len(encoded)))
    sys.stdout.buffer.write(encoded)
    sys.stdout.buffer.flush()


def main():
    log("host started")
    msg = read_message()
    if msg is None:
        log("no message received")
        return

    if isinstance(msg, dict) and "error" in msg:
        send_message({"ok": False, "error": msg["error"]})
        log(f"sent error response: {msg['error']}")
        return

    url = ""
    if isinstance(msg, dict):
        url = msg.get("url") or msg.get("text") or ""

    if not isinstance(url, str) or not url.strip():
        send_message({"ok": False, "error": "missing_url"})
        log("missing_url")
        return

    try:
        attempts = []

        res = subprocess.run(
            ["open", "-b", APP_BUNDLE_ID, url],
            check=False,
            capture_output=True,
            text=True,
        )
        attempts.append(("open -b", res))

        if res.returncode != 0:
            res = subprocess.run(
                ["open", "-a", APP_NAME, url],
                check=False,
                capture_output=True,
                text=True,
            )
            attempts.append(("open -a name", res))

        if res.returncode != 0:
            res = subprocess.run(
                ["open", "-a", "/Applications/ChatGPT Atlas.app", url],
                check=False,
                capture_output=True,
                text=True,
            )
            attempts.append(("open -a path", res))

        if res.returncode != 0:
            res = subprocess.run(
                ["open", "/Applications/ChatGPT Atlas.app", "--args", url],
                check=False,
                capture_output=True,
                text=True,
            )
            attempts.append(("open path --args", res))

        for label, r in attempts:
            log(f"{label} exit={r.returncode} stderr={r.stderr.strip()!r}")

        if res.returncode == 0:
            send_message({"ok": True})
            log("sent ok response")
        else:
            send_message({"ok": False, "error": "open_failed"})
            log("sent error response: open_failed")
    except Exception as exc:
        send_message({"ok": False, "error": str(exc)})
        log(f"exception: {exc!r}")


if __name__ == "__main__":
    main()

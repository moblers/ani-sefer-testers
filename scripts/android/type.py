"""Replaces the focused field's content. `adb shell input text` only types ASCII, so
a text with Hebrew (or any other non-ASCII letter) goes through ADBKeyBoard, which
scripts/android/run_agent.sh installs. The phone's own keyboard is put back right after,
so screenshots still show it. Without ADBKeyBoard, other letters are stripped.
Usage: python3 scripts/android/type.py "text" """
import base64, os, shlex, subprocess, sys, time, unicodedata

UNICODE_IME = "com.android.adbkeyboard/.AdbIME"


def type_unicode(text, env):
    """Commits the text through ADBKeyBoard. False when the phone does not have it."""
    def shell(*a):
        r = subprocess.run(["adb", "shell", *a], env=env, capture_output=True, text=True, encoding="utf-8")
        return (r.stdout or "").strip()

    if UNICODE_IME not in shell("ime", "list", "-s").split():
        return False
    before = shell("settings", "get", "secure", "default_input_method")
    shell("ime", "set", UNICODE_IME)
    try:
        time.sleep(2)   # the field has to connect to the new keyboard
        payload = base64.b64encode(text.encode("utf-8")).decode()
        shell("am", "broadcast", "-a", "ADB_INPUT_B64", "-p", UNICODE_IME.split("/")[0], "--es", "msg", payload)
        time.sleep(1)
    finally:
        if before and before != "null" and before != UNICODE_IME:
            shell("ime", "set", shlex.quote(before))
        else:
            shell("ime", "reset")
    return True


def prepare_lines(text):
    """Strip accents and control characters, splitting newlines into separate lines."""
    ascii_text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    normalized = ascii_text.replace("\r\n", "\n").replace("\r", "\n").replace("\t", " ")
    cleaned = "".join(ch for ch in normalized if ch == "\n" or 32 <= ord(ch) < 127)
    return cleaned.split("\n")


def quote_adb_text(line):
    """Encode spaces for `adb shell input text` and quote for the device's /bin/sh."""
    return shlex.quote(line.replace(" ", "%s"))


def type_text(text, env=None):
    lines = prepare_lines(text)
    log = os.environ.get("ECR_ACTION_LOG")
    if log:  # one note for the whole typing, instead of one per key (see scripts/android/shim/adb)
        try:
            with open(log, "a", encoding="utf-8") as f:
                f.write("0\ttype\t" + " ".join(lines) + "\n")
        except OSError:
            pass
    run_env = dict(os.environ if env is None else env, ECR_SHIM_QUIET="1")
    subprocess.run(["adb", "shell", "input", "keyevent", "KEYCODE_MOVE_END"], env=run_env)
    subprocess.run(["adb", "shell", "input", "keyevent", *(["67"] * 40)], env=run_env)  # 40 backspaces
    if not text.isascii() and type_unicode(text, run_env):
        return
    for idx, line in enumerate(lines):
        if idx > 0:
            subprocess.run(["adb", "shell", "input", "keyevent", "KEYCODE_ENTER"], env=run_env)
        if line:
            subprocess.run(["adb", "shell", "input", "text", quote_adb_text(line)], env=run_env)


if __name__ == "__main__":
    type_text(sys.argv[1])
    print("typed: check it on the next screenshot")

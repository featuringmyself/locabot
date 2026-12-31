

import subprocess


def run(*cmd: str, stdin: str | None = None) -> str:
    """
    Run a command and return the output.
    """
    try:
        r = subprocess.run(cmd, input=stdin, capture_output=True, text=True, check=True, timeout=20)
    except subprocess.TimeoutExpired:
        return "ERROR: command timed out"

    if r.returncode != 0:
        return f"ERROR: command failed with return code {r.returncode}"

    return r.stdout or "OK"

def osa (script: str, *args: str) -> str:
    """Run Applesscirpt. Values go in as argv"""

    return run ("osascript", "-e", "on run argv", "-e", script, "-e", "end run", *args)
    
import re
import subprocess
import time
from pathlib import Path
from typing import Literal

from langchain_core.tools import tool


def run(*cmd: str, stdin: str | None = None) -> str:
    """Run a command. Errors come back as text so the agent can react."""
    try:
        r = subprocess.run(cmd, input=stdin, capture_output=True, text=True, timeout=20)
    except subprocess.TimeoutExpired:
        return "ERROR: command timed out"
    if r.returncode != 0:
        return f"ERROR: {r.stderr.strip()}"
    return r.stdout.strip() or "OK"


def osa(script: str, *args: str) -> str:
    """Run AppleScript. Values go in as argv, never pasted into the script."""
    return run("osascript", "-e", "on run argv", "-e", script, "-e", "end run", *args)


# Sound
@tool
def get_sound_settings() -> str:
    """Get output volume (0-100) and whether sound is muted."""
    return osa("return (get volume settings)")


@tool
def set_volume(level: int) -> str:
    """Set output volume to an exact level from 0 to 100."""
    level = max(0, min(level, 100))
    return osa(f"set volume output volume {level}")


@tool
def set_mute(muted: bool) -> str:
    """Mute (true) or unmute (false) the sound."""
    return osa(f"set volume output muted {str(muted).lower()}")


@tool
def control_media(action: Literal["playpause", "next track", "previous track"],
                  player: Literal["Music", "Spotify"] = "Music") -> str:
    """Play/pause or skip tracks in Music or Spotify."""
    return osa(f'tell application "{player}" to {action}')


# Screen
@tool
def change_brightness(direction: Literal["up", "down"], steps: int = 1) -> str:
    """Raise or lower screen brightness by 1-16 steps."""
    code = 144 if direction == "up" else 145
    result = "OK"
    for _ in range(max(1, min(steps, 16))):
        result = osa(f'tell application "System Events" to key code {code}')
        if result.startswith("ERROR"):
            break
    return result


@tool
def set_dark_mode(enabled: bool) -> str:
    """Turn macOS dark mode on or off."""
    return osa('tell application "System Events" to tell appearance preferences '
               f"to set dark mode to {str(enabled).lower()}")


@tool
def sleep_display() -> str:
    """Turn the display off now."""
    return run("pmset", "displaysleepnow")


@tool
def take_screenshot() -> str:
    """Save a screenshot to the Desktop."""
    path = Path.home() / "Desktop" / f"screenshot-{int(time.time())}.png"
    result = run("screencapture", "-x", str(path))
    return result if result.startswith("ERROR") else f"Saved {path}"


# Apps and web
@tool
def list_applications() -> str:
    """List installed applications."""
    folders = ["/Applications", "/System/Applications", str(Path.home() / "Applications")]
    return ", ".join(sorted({p.stem for f in folders for p in Path(f).glob("*.app")}))


@tool
def open_application(name: str) -> str:
    """Open an application by name."""
    return run("open", "-a", name)


@tool
def quit_application(name: str) -> str:
    """Quit an application by name."""
    return osa("tell application (item 1 of argv) to quit", name)


@tool
def open_url(url: str) -> str:
    """Open a web page (http or https only)."""
    if not url.startswith(("http://", "https://")):
        return "ERROR: only http/https URLs are allowed"
    return run("open", url)


# System
@tool
def get_battery() -> str:
    """Get battery level and charging status."""
    return run("pmset", "-g", "batt")


@tool
def set_wifi(on: bool) -> str:
    """Turn Wi-Fi on or off."""
    ports = run("networksetup", "-listallhardwareports")
    match = re.search(r"Hardware Port: Wi-Fi\s+Device: (\w+)", ports)
    if not match:
        return "ERROR: no Wi-Fi device found"
    return run("networksetup", "-setairportpower", match.group(1), "on" if on else "off")


@tool
def get_clipboard() -> str:
    """Read the text on the clipboard."""
    return run("pbpaste")


@tool
def set_clipboard(text: str) -> str:
    """Copy text to the clipboard."""
    return run("pbcopy", stdin=text)


@tool
def show_notification(message: str) -> str:
    """Show a desktop notification."""
    return osa('display notification (item 1 of argv) with title "Agent"', message)


TOOLS = [
    get_sound_settings, set_volume, set_mute, control_media,
    change_brightness, set_dark_mode, sleep_display, take_screenshot,
    list_applications, open_application, quit_application, open_url,
    get_battery, set_wifi, get_clipboard, set_clipboard, show_notification,
]
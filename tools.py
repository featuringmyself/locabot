from langchain_core.tools import tool
import subprocess


@tool
def volume_change(level: int):
    """
    Set the volume to a given level.
    """

    level = max(0, min(level, 100))
    change = subprocess.run(
                ["osascript", "-e", f"set volume output volume {level}"],
                capture_output=True,
                text=True,
                check=True,
            )
    print(change.stdout)

    return f"Volume set to {level}%"


@tool
def get_volume():
    """
    Get the current volume of the computer.
    """
    volume = subprocess.run(
        ["osascript", "-e", "output volume of (get volume settings)"],
        capture_output=True,
        text=True,
        check=True,
    )
    return volume.stdout


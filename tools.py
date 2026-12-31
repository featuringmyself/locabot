from langchain_core.tools import tool
import subprocess


@tool
def volume_change(level: int):
    """
    Set the volume to a given level via osascript.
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
    Get the current volume of the computer via osascript.
    """
    volume = subprocess.run(
        ["osascript", "-e", "output volume of (get volume settings)"],
        capture_output=True,
        text=True,
        check=True,
    )
    return volume.stdout



# wont work without necessary permissions
@tool
def increase_brightness():
    """
    Increase the brightness of the screen via osascript.
    """
    
    subprocess.run(
        ["osascript", "-e", 'tell application "System Events" to key code 144'],
        capture_output=True,
        text=True,
        check=True,
    )
    return f"Brightness increased"


# wont work without necessary permissions
@tool 
def decrease_brightness():
    """
    Decrease the brightness of the screen via osascript.
    """
    
    subprocess.run(
        ["osascript", "-e", "'tell application \"System Events\" to key code 145'"],
        capture_output=True,
        text=True,
        check=True,
    )
    return f"Brightness decreased"


@tool
def list_all_applications():
    """
    List all applications on the computer via osascript.
    """
    applications = subprocess.run(
        ["osascript", "-e", "do shell script \"system_profiler SPApplicationsDataType\""],
        capture_output=True,
        text=True,
        check=True,
    )
    return applications.stdout

@tool 
def open_application(application: str):
    """
    Open a given application on the computer via osascript.
    """
    subprocess.run(
        ["osascript", "-e", f'tell application "{application}" to activate'],
        capture_output=True,
        text=True,
        check=True,
    )
    return f"Application {application} opened"


@tool
def close_application(application: str):
    """
    Close a given application on the computer via osascript.
    """
    subprocess.run(
        ["osascript", "-e", f'tell application "{application}" to quit'],
        capture_output=True,
        text=True,
        check=True,
    )
    return f"Application {application} closed"


@tool
def open_url(url: str):
    """
    Open a given url on the computer via osascript.
    """
    subprocess.run(
        ["osascript", "-e", f'open location "{url}"'],
        capture_output=True,
        text=True,
        check=True,
    )
    return f"URL {url} opened"
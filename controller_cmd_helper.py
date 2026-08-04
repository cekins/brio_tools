"""
A script that adds some quality-of-life features to the Controller Alarms tools.

Specifically adds automatic port detection and automatic terminal launching.
"""

from source import isolation_module_port
from pathlib import Path
import json
import subprocess

_PYTHON_EXE_NAME = 'python'

_CMD_TEST_SCRIPTS_DIR_PATH = Path('C:/Users/ChandlerElkins/Documents/automation_tools/CmdTestScripts')

_APP_DIR_PATH = _CMD_TEST_SCRIPTS_DIR_PATH / 'scripts/SimulateAlarmsConsoleApp'
_APP_NAME = 'main.py'

_SETTINGS_PATH = _CMD_TEST_SCRIPTS_DIR_PATH / 'src/cmd_tools/common/settings.json'


def add_port_to_json(port: str) -> None:
    """Adds the specified port to the settings file

    Args:
        port: port name (ex. COM3)
    """
    # read settings
    with _SETTINGS_PATH.open('r') as fp:
        settings = json.load(fp)

    # alter settings
    settings['com_port'] = port

    # write settings
    with _SETTINGS_PATH.open('w') as fp:
        json.dump(settings, fp, indent=4)


def launch_gui():
    """Launches the GUI using a subprocess"""
    cmd = [_PYTHON_EXE_NAME, _APP_NAME]
    subprocess.run(cmd, cwd=_APP_DIR_PATH, check=True)


def main():
    port = isolation_module_port.get_port()
    add_port_to_json(port)
    launch_gui()


if __name__ == '__main__':
    main()

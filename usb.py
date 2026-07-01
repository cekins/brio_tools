"""TODO"""
import subprocess
from ctypes import windll
import string

from pathlib import Path


def _get_drives():
    """TODO"""
    drives = set()
    bitmask = windll.kernel32.GetLogicalDrives()
    for letter in string.ascii_uppercase:
        if bitmask & 1:
            drives.add(f'{letter}:')
        bitmask >>= 1
    return drives


def get_usb_drive() -> Path:
    """TODO
    Assumptions:
        * C: is main drive
        * USB drive is only other drive
    """
    usb_drives = _get_drives()
    usb_drives.discard('C:')

    if len(usb_drives) > 1:
        raise RuntimeError('More than 1 USB drive detected')
    elif len(usb_drives) < 1:
        raise RuntimeError('No USB drive detected')

    return Path(usb_drives.pop())


def eject_usb_drive(usb_path: Path):
    """TODO
    (New-Object -ComObject Shell.Application).Namespace(17).ParseName("D:").InvokeVerb("Eject")
    """
    cmd = ['powershell.exe', '-Command',
           f'(New-Object -ComObject Shell.Application).Namespace(17).ParseName("{usb_path.drive}").InvokeVerb("Eject")']
    subprocess.run(cmd, check=True)

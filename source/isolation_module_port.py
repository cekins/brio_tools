"""
Module for finding the port of the isolation module automatically without needing to check COM values manually
"""
from serial.tools import list_ports

# Vendor ID - the ID of the manufacturer (Silicon Labs)
VID = 4292

# Product ID - the ID of the model of device manufactured
PID = 60000

# Serial Number - Sometimes its necessary to whitelist specific devices with serial number. Shouldn't be needed here
SERIAL_NUMBER = '14C2A03EE97BED11A4C4BADE2F219A6D'


def get_port() -> str:
    """Returns the port name of the port connected to the Isolation Module
    Returns:
        The port name
    Raises:
        RuntimeError
        """
    ports = set()
    for port in list_ports.comports():
        if port.pid == PID and port.vid == VID:
            ports.add(port.device)

    # check that only one isolation module is found
    if len(ports) != 1:
        if len(ports) > 1:
            error_str = 'Multiple Isolation Modules found'
        elif not ports:
            error_str = 'No Isolation Module found'
        raise RuntimeError(error_str)

    return ports.pop()

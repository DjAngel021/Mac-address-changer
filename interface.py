
import os
import re

from system_utils import run_command


def get_interfaces():
    """Return available network interface names."""
    interfaces_path = "/sys/class/net"

    if not os.path.isdir(interfaces_path):
        raise RuntimeError(
            "Could not access network interfaces."
        )

    return sorted(os.listdir(interfaces_path))


def get_interface_info(interface):
    """Return the MAC address and interface state."""
    output = run_command(
        [
            "ip",
            "-o",
            "link",
            "show",
            "dev",
            interface,
        ]
    )

    mac_match = re.search(
        r"link/ether\s+([0-9a-fA-F:]{17})",
        output,
    )

    if not mac_match:
        raise RuntimeError(
            f"Could not retrieve MAC address for {interface}."
        )

    mac = mac_match.group(1).lower()

    flags_match = re.search(
        r"<([^>]*)>",
        output,
    )

    if not flags_match:
        raise RuntimeError(
            f"Could not retrieve interface state for {interface}."
        )

    flags = flags_match.group(1).split(",")

    is_up = "UP" in flags

    return mac, is_up


def display_interfaces():
    """Display available network interfaces."""
    interfaces = get_interfaces()

    print("\nAvailable network interfaces")
    print("-" * 55)

    for interface in interfaces:
        try:
            mac, is_up = get_interface_info(interface)

            state = "UP" if is_up else "DOWN"

            print(
                f"{interface:<15} "
                f"{mac:<20} "
                f"{state}"
            )

        except RuntimeError:
            print(
                f"{interface:<15} "
                "Information unavailable"
            )

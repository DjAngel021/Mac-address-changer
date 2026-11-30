
import argparse
import os
import shutil
import sys

from changer import change_mac
from interface import (
    display_interfaces,
    get_interfaces,
)
from mac_utils import (
    generate_random_mac,
    validate_mac,
)


def check_requirements():
    """Check operating system and permissions."""
    if sys.platform != "linux":
        raise RuntimeError(
            "This program currently supports Linux only."
        )

    if shutil.which("ip") is None:
        raise RuntimeError(
            "The 'ip' command is missing. "
            "Install iproute2."
        )

    if os.geteuid() != 0:
        raise RuntimeError(
            "Administrator privileges are required. "
            "Run this program using sudo."
        )


def main():
    parser = argparse.ArgumentParser(
        description="Linux MAC address changer"
    )

    parser.add_argument(
        "-i",
        "--interface",
        help="Network interface name",
    )

    parser.add_argument(
        "-m",
        "--mac",
        help="New MAC address",
    )

    parser.add_argument(
        "--random",
        action="store_true",
        help="Generate a random MAC address",
    )

    parser.add_argument(
        "--list",
        action="store_true",
        help="List available network interfaces",
    )

    args = parser.parse_args()

    try:
        check_requirements()

        if args.list:
            display_interfaces()
            return

        interfaces = get_interfaces()

        if args.interface:
            interface = args.interface
        else:
            display_interfaces()

            interface = input(
                "\nEnter interface name: "
            ).strip()

        if interface not in interfaces:
            raise ValueError(
                f"Invalid interface: {interface}"
            )

        if args.random and args.mac:
            raise ValueError(
                "Use either --random or --mac, "
                "not both."
            )

        if args.random:
            new_mac = generate_random_mac()

        elif args.mac:
            new_mac = validate_mac(args.mac)

        else:
            new_mac = generate_random_mac()

        change_mac(interface, new_mac)

    except KeyboardInterrupt:
        print("\nOperation cancelled.")

    except (RuntimeError, ValueError) as error:
        print(
            f"\nError: {error}",
            file=sys.stderr,
        )

        sys.exit(1)


if __name__ == "__main__":
    main()

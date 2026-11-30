
from interface import get_interface_info
from system_utils import run_command


def change_mac(interface, new_mac):
    """Change a network interface's MAC address."""
    original_mac, was_up = get_interface_info(interface)

    print(f"\nInterface       : {interface}")
    print(f"Original MAC    : {original_mac}")
    print(f"Requested MAC   : {new_mac}")

    try:
        # Disable the interface.
        run_command(
            [
                "ip",
                "link",
                "set",
                "dev",
                interface,
                "down",
            ]
        )

        # Apply the new MAC address.
        run_command(
            [
                "ip",
                "link",
                "set",
                "dev",
                interface,
                "address",
                new_mac,
            ]
        )

        # Restore the original interface state.
        if was_up:
            run_command(
                [
                    "ip",
                    "link",
                    "set",
                    "dev",
                    interface,
                    "up",
                ]
            )

        # Verify the change.
        current_mac, _ = get_interface_info(interface)

        if current_mac != new_mac:
            raise RuntimeError(
                "MAC address verification failed."
            )

        print(f"New MAC         : {current_mac}")
        print(
            "Status          : "
            "MAC address changed successfully."
        )

    except Exception:
        print(
            "\nChange failed. Attempting restoration..."
        )

        try:
            run_command(
                [
                    "ip",
                    "link",
                    "set",
                    "dev",
                    interface,
                    "down",
                ]
            )

            run_command(
                [
                    "ip",
                    "link",
                    "set",
                    "dev",
                    interface,
                    "address",
                    original_mac,
                ]
            )

            if was_up:
                run_command(
                    [
                        "ip",
                        "link",
                        "set",
                        "dev",
                        interface,
                        "up",
                    ]
                )

            print("Original MAC address restored.")

        except RuntimeError as restore_error:
            print(
                f"WARNING: Restoration failed: "
                f"{restore_error}"
            )

        raise

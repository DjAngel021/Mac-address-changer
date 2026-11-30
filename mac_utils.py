
import random
import re


MAC_PATTERN = re.compile(
    r"^(?:[0-9a-fA-F]{2}:){5}[0-9a-fA-F]{2}$"
)


def validate_mac(mac):
    """Validate and normalize a MAC address."""
    if not MAC_PATTERN.fullmatch(mac):
        raise ValueError(
            "Invalid MAC address format. "
            "Expected: 00:11:22:33:44:55"
        )

    return mac.lower()


def generate_random_mac():
    """Generate a random locally administered unicast MAC."""
    first_byte = random.randint(0, 255)

    # Set locally administered bit.
    first_byte |= 0b00000010

    # Clear multicast bit.
    first_byte &= 0b11111110

    remaining_bytes = [
        random.randint(0, 255)
        for _ in range(5)
    ]

    mac_bytes = [first_byte] + remaining_bytes

    return ":".join(
        f"{byte:02x}" for byte in mac_bytes
    )


import subprocess


def run_command(command):
    """Execute a system command and return its output."""
    try:
        result = subprocess.run(
            command,
            check=True,
            capture_output=True,
            text=True,
        )

        return result.stdout.strip()

    except subprocess.CalledProcessError as error:
        message = error.stderr.strip() or str(error)

        raise RuntimeError(message) from error

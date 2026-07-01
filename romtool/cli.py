from pathlib import Path


def get_rom_path() -> Path:
    """
    Ask the user for the ROM library path.
    """

    path = input("Enter the path to your ROM library: ")

    return Path(path)
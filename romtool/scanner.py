from pathlib import Path


def scan(path: Path) -> list[Path]:
    """
    Return a list of every file in the ROM library.
    """

    return [item for item in path.rglob("*") if item.is_file()]
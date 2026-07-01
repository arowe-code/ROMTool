from romtool.cli import get_rom_path
from romtool.scanner import scan


def main():
    print("===================================")
    print("          ROMTool v0.1")
    print("===================================")
    print()

    rom_path = get_rom_path()

    print()
    print("Scanning...")
    print()

    files = scan(rom_path)

    print(f"Found {len(files)} files.")


if __name__ == "__main__":
    main()
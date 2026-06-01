import argparse
import shutil
from pathlib import Path


def copy_files(source_dir, destination_dir):
    """Copy files recursively and sort them by extension."""
    source_path = Path(source_dir)
    destination_path = Path(destination_dir)

    if not source_path.exists() or not source_path.is_dir():
        print(f"Source directory does not exist: {source_path}")
        return

    try:
        for item in source_path.iterdir():
            if item.is_dir():
                copy_files(item, destination_path)
            elif item.is_file():
                extension = item.suffix[1:].lower() or "no_extension"
                target_folder = destination_path / extension
                target_folder.mkdir(parents=True, exist_ok=True)

                target_file = target_folder / item.name
                shutil.copy2(item, target_file)
                print(f"Copied: {item} -> {target_file}")
    except PermissionError:
        print(f"Permission denied: {source_path}")
    except OSError as error:
        print(f"Error while processing {source_path}: {error}")


def main():
    parser = argparse.ArgumentParser(description="Recursive file sorter")
    parser.add_argument("source", help="Source directory")
    parser.add_argument("destination", nargs="?", default="dist", help="Destination directory")
    args = parser.parse_args()

    copy_files(args.source, args.destination)


if __name__ == "__main__":
    main()

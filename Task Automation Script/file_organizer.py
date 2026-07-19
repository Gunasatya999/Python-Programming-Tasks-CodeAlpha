"""Organize files in a chosen folder into category subfolders."""

from pathlib import Path
import shutil

CATEGORIES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".webp"},
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".xlsx", ".pptx"},
    "Audio": {".mp3", ".wav", ".m4a"},
    "Videos": {".mp4", ".mkv", ".mov"},
    "Archives": {".zip", ".rar", ".7z"},
}


def category_for(file: Path) -> str:
    for category, extensions in CATEGORIES.items():
        if file.suffix.lower() in extensions:
            return category
    return "Other"


def available_destination(destination: Path) -> Path:
    """Avoid overwriting a file that already exists in the destination."""
    if not destination.exists():
        return destination
    counter = 1
    while True:
        candidate = destination.with_name(f"{destination.stem} ({counter}){destination.suffix}")
        if not candidate.exists():
            return candidate
        counter += 1


def organize(folder: Path) -> int:
    moved = 0
    for item in folder.iterdir():
        if not item.is_file():
            continue
        destination_dir = folder / category_for(item)
        destination_dir.mkdir(exist_ok=True)
        shutil.move(str(item), available_destination(destination_dir / item.name))
        moved += 1
    return moved


def main() -> None:
    path_text = input("Folder to organize (press Enter for the current folder): ").strip()
    folder = Path(path_text).expanduser() if path_text else Path.cwd()
    if not folder.is_dir():
        print("That folder does not exist.")
        return
    print(f"Moved {organize(folder)} file(s) into category folders.")


if __name__ == "__main__":
    main()

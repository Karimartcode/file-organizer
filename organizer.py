import os
import shutil


def scan_directory(path):
    files = []
    for entry in os.listdir(path):
        full_path = os.path.join(path, entry)
        if os.path.isfile(full_path):
            files.append(full_path)
    return files


EXTENSION_MAP = {
    "images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg"],
    "documents": [".pdf", ".doc", ".docx", ".txt", ".odt", ".xls", ".xlsx"],
    "videos": [".mp4", ".avi", ".mkv", ".mov", ".wmv"],
    "audio": [".mp3", ".wav", ".flac", ".aac", ".ogg"],
    "code": [".py", ".c", ".java", ".js", ".html", ".css", ".cpp", ".h"],
    "archives": [".zip", ".tar", ".gz", ".rar", ".7z"],
}


def get_category(filename):
    ext = os.path.splitext(filename)[1].lower()
    for category, extensions in EXTENSION_MAP.items():
        if ext in extensions:
            return category
    return "other"


def create_folders(base_path, categories):
    for cat in categories:
        folder = os.path.join(base_path, cat)
        if not os.path.exists(folder):
            os.makedirs(folder)


def move_file(src, dest_dir):
    filename = os.path.basename(src)
    dest = os.path.join(dest_dir, filename)
    if os.path.exists(dest):
        name, ext = os.path.splitext(filename)
        counter = 1
        while os.path.exists(dest):
            dest = os.path.join(dest_dir, f"{name}_{counter}{ext}")
            counter += 1
    shutil.move(src, dest)
    return dest


def organize(path, dry_run=False):
    files = scan_directory(path)
    categories = set()
    moves = []
    for f in files:
        cat = get_category(f)
        categories.add(cat)
        dest_dir = os.path.join(path, cat)
        moves.append((f, dest_dir, cat))
    if not dry_run:
        create_folders(path, categories)
    results = []
    for src, dest_dir, cat in moves:
        if dry_run:
            results.append(f"[DRY RUN] {os.path.basename(src)} -> {cat}/")
        else:
            dest = move_file(src, dest_dir)
            results.append(f"{os.path.basename(src)} -> {cat}/")
    return results

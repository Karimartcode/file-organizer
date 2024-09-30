import os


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

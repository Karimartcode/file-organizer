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

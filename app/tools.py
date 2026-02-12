import os

def read_file(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception:
        return ""

def scan_project(root_dir, supported_ext):
    project_files = {}

    for root, _, files in os.walk(root_dir):
        for file in files:
            if any(file.endswith(ext) for ext in supported_ext):
                path = os.path.join(root, file)
                project_files[path] = read_file(path)

    return project_files

import os


def detect_file_type(file_path):
    ext = os.path.splitext(file_path)[1].lower()

    if ext == ".pdf":
        return "pdf"
    elif ext in [".png", ".jpg", ".jpeg", ".tiff"]:
        return "image"
    else:
        raise ValueError("Unsupported file type")
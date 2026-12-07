import os
import json

root = r"C:\Users\dance\Box\open-minyo"
metadata = {"files": [], "folders": []}

for dirpath, dirnames, filenames in os.walk(root):
    rel_dir = os.path.relpath(dirpath, root)
    if rel_dir == ".":
        rel_dir = ""

    if dirnames:
        metadata["folders"].append({
            "path": rel_dir,
            "count": len(dirnames)
        })

    for fname in filenames:
        full_path = os.path.join(dirpath, fname)
        rel_path = os.path.relpath(full_path, root)
        ext = os.path.splitext(fname)[1].lower()

        category = "other"
        if ext in [".jpg", ".jpeg", ".png", ".gif", ".svg"]:
            category = "image"
        elif ext in [".mp3", ".wav", ".flac", ".m4a"]:
            category = "audio"
        elif ext in [".mp4", ".avi", ".mov", ".wmv"]:
            category = "video"
        elif ext in [".md", ".txt", ".pdf", ".html"]:
            category = "document"
        elif ext in [".py", ".js", ".ts", ".css", ".json"]:
            category = "code"

        metadata["files"].append({
            "name": fname,
            "path": rel_path,
            "extension": ext,
            "category": category
        })

with open(os.path.join(root, "metadata.json"), "w", encoding="utf-8") as f:
    json.dump(metadata, f, ensure_ascii=False, indent=2)

print(f"metadata.json created: {len(metadata['files'])} files, {len(metadata['folders'])} folders")
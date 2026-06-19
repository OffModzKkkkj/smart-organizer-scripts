import os
import shutil
from pathlib import Path

def organize_folder(target_path):
    """
    Organizes a folder by moving files into subfolders based on their extensions.
    """
    mapping = {
        'Documents': ['.pdf', '.docx', '.txt', '.md', '.csv'],
        'Images': ['.jpg', '.jpeg', '.png', '.gif', '.svg'],
        'Code': ['.py', '.js', '.html', '.css', '.cpp', '.java'],
        'Archives': ['.zip', '.tar', '.gz', '.rar'],
        'Media': ['.mp3', '.mp4', '.wav', '.mov']
    }

    target_dir = Path(target_path)
    if not target_dir.exists():
        print("Path does not exist.")
        return

    for item in target_dir.iterdir():
        if item.is_file():
            ext = item.suffix.lower()
            moved = False
            for folder, extensions in mapping.items():
                if ext in extensions:
                    dest_folder = target_dir / folder
                    dest_folder.mkdir(exist_ok=True)
                    shutil.move(str(item), str(dest_folder / item.name))
                    print(f"Moved {item.name} to {folder}")
                    moved = True
                    break
            
            if not moved:
                others = target_dir / 'Others'
                others.mkdir(exist_ok=True)
                shutil.move(str(item), str(others / item.name))
                print(f"Moved {item.name} to Others")

if __name__ == "__main__":
    # To test: python3 organizer.py --path ./my_messy_folder
    import sys
    if len(sys.argv) > 1:
        organize_folder(sys.argv[1])
    else:
        print("Please provide a path to organize.")

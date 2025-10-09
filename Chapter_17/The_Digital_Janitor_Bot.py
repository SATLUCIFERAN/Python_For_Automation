
from pathlib import Path
import shutil

file_type_map = {
    '.pdf': 'PDFs', '.txt': 'Text_Files', '.rtf': 'Text_Files',
    '.docx': 'Documents', '.doc': 'Documents', '.odt': 'Documents',
    '.pages': 'Documents',
    '.xlsx': 'Spreadsheets', '.xls': 'Spreadsheets', '.csv': 'Data',
    '.json': 'Data', '.xml': 'Data',
    '.jpg': 'Images', '.jpeg': 'Images', '.png': 'Images', '.gif': 'Images',    
    '.bmp': 'Images', '.tif': 'Images', '.heic': 'Images', '.webp': 'Images',
    '.mp4': 'Videos', '.mov': 'Videos', '.avi': 'Videos', '.mkv': 'Videos',
    '.flv': 'Videos', '.wmv': 'Videos',
    '.mp3': 'Audio', '.wav': 'Audio', '.flac': 'Audio', '.aac': 'Audio',
    '.zip': 'Archives', '.rar': 'Archives', '.7z': 'Archives', '.tar': 'Archives',
    '.exe': 'Programs', '.dmg': 'Programs', '.py': 'Code', '.js': 'Code',
    '.html': 'Code', '.css': 'Code', '.c': 'Code', '.cpp': 'Code'
}

for folder_name in set(file_type_map.values()):
    destination_folder = Path.home() / "Downloads" / folder_name
    destination_folder.mkdir(exist_ok=True) 

print("The bot has prepared the new filing cabinets.")


downloads_path = Path.home() / "Downloads"

for file_path in downloads_path.iterdir():
    if file_path.is_file():
        extension = file_path.suffix.lower()

        if extension in file_type_map:
            destination_folder_name = file_type_map[extension]
            destination_path = downloads_path / destination_folder_name

            shutil.move(str(file_path), str(destination_path))
            print(f"Moved '{file_path.name}' \
                  to the '{destination_folder_name}' folder.")
        else:
            print(f"Skipping '{file_path.name}'. Unknown file type.")

print("\nCleanup complete! Your Downloads folder is now spotless.")
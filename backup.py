import os
import shutil
import json
from datetime import datetime

CONFIG_FILE = "config.json"
LOG_FILE = "log.txt"

def load_config():
    with open(CONFIG_FILE, "r") as f:
        return json.load(f)

def log_action(message):
    with open(LOG_FILE, "a") as log:
        log.write(f"[{datetime.now()}] {message}\n")

def backup_files():
    config = load_config()
    source = config.get("source_folder", "source")
    backup = config.get("backup_folder", "backup")

    if not os.path.exists(source):
        os.makedirs(source)
        print(f"Folder '{source}' created. Add files and run again.")
        return

    if not os.path.exists(backup):
        os.makedirs(backup)

    files = os.listdir(source)

    if not files:
        print("No files to back up.")
        return

    for file in files:
        source_path = os.path.join(source, file)
        backup_path = os.path.join(backup, file)

        if os.path.isfile(source_path):
            if not os.path.exists(backup_path):
                shutil.copy2(source_path, backup_path)
                log_action(f"Backed up {file}")

    print("Backup completed successfully.")

if __name__ == "__main__":
    backup_files()

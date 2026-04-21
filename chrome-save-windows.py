#!/usr/bin/env python3
import os
import shutil
from pathlib import Path
from datetime import datetime

def save_chrome_session():
    home = Path.home()
    source_dir = home / ".config/google-chrome/Default/Sessions"
    backup_root = home / ".chrome_session_backups"
    
    # Generate timestamped target directory
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    target_dir = backup_root / timestamp

    if not source_dir.exists():
        print(f"Error: Chrome session directory not found at {source_dir}")
        return

    try:
        target_dir.mkdir(parents=True, exist_ok=True)
        
        # Identify relevant session files
        files_to_copy = list(source_dir.glob("Session_*")) + list(source_dir.glob("Tabs_*"))
        
        if not files_to_copy:
            print("No active session files found to back up.")
            return

        for file_path in files_to_copy:
            shutil.copy2(file_path, target_dir / file_path.name)
            
        print(f"Successfully backed up {len(files_to_copy)} files to: {target_dir}")
        
    except Exception as e:
        print(f"Error during backup: {e}")

if __name__ == "__main__":
    save_chrome_session()


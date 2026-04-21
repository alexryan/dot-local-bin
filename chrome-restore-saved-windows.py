#!/usr/bin/env python3
import os
import sys
import shutil
import subprocess
from pathlib import Path

def restore_chrome_session():
    home = Path.home()
    target_dir = home / ".config/google-chrome/Default/Sessions"
    backup_root = home / ".chrome_session_backups"
    chrome_exe = "google-chrome-stable"

    # 1. Safety Check: Is Chrome running?
    try:
        subprocess.check_output(["pgrep", "-x", "chrome"])
        print("Error: Google Chrome is still running. Close it before restoring.")
        sys.exit(1)
    except subprocess.CalledProcessError:
        # pgrep returns non-zero if no process is found (which is what we want)
        pass

    # 2. Determine Backup Source
    if len(sys.argv) > 1:
        # User provided a specific backup directory or timestamp
        arg = sys.argv[1]
        source_dir = backup_root / arg if not os.path.isabs(arg) else Path(arg)
    else:
        # Default to the most recent backup
        backups = sorted(backup_root.iterdir(), key=os.path.getmtime, reverse=True)
        if not backups:
            print(f"No backups found in {backup_root}")
            return
        source_dir = backups[0]

    if not source_dir.exists():
        print(f"Error: Backup source {source_dir} does not exist.")
        print("Available backups:")
        for b in sorted(backup_root.iterdir()):
            print(f"  {b.name}")
        return

    # 3. Wipe and Restore
    print(f"Restoring session from: {source_dir}")
    try:
        # Remove existing session files
        for f in target_dir.glob("Session_*"): f.unlink()
        for f in target_dir.glob("Tabs_*"): f.unlink()

        # Copy files from backup
        for file_path in source_dir.glob("*"):
            if "Session_" in file_path.name or "Tabs_" in file_path.name:
                shutil.copy2(file_path, target_dir / file_path.name)

        # 4. Launch Chrome
        print("Launching Chrome with --restore-last-session...")
        # Use Popen with start_new_session to detach from terminal (nohup behavior)
        subprocess.Popen([chrome_exe, "--restore-last-session"], 
                         stdout=subprocess.DEVNULL, 
                         stderr=subprocess.DEVNULL, 
                         start_new_session=True)
        
    except Exception as e:
        print(f"Error during restoration: {e}")

if __name__ == "__main__":
    restore_chrome_session()


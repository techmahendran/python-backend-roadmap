# A module is a .py file. A package is a directory of modules.
from datetime import datetime, timezone
from pathlib import Path

def current_utc_time():
    return datetime.now(timezone.utc)

if __name__ == "__main__":
    print("Current UTC:", current_utc_time())
    print("Current folder:", Path.cwd())

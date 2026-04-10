from datetime import datetime
from pathlib import Path
import shutil

DB_FILE = Path("restaurant_inventory.db")
BACKUP_DIR = Path("backups")


def create_backup():
    BACKUP_DIR.mkdir(exist_ok=True)
    if not DB_FILE.exists():
        return None
    filename = BACKUP_DIR / f"backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.db"
    shutil.copy2(DB_FILE, filename)
    return str(filename)


def restore_backup(path: str):
    source = Path(path)
    if not source.exists():
        return False
    shutil.copy2(source, DB_FILE)
    return True

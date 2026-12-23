from pathlib import Path
import json

data = {"name": "Task Manager", "active": True}
file_path = Path("sample.json")

# `with` closes the file automatically.
file_path.write_text(json.dumps(data, indent=2), encoding="utf-8")
loaded = json.loads(file_path.read_text(encoding="utf-8"))
print(loaded)

# Remove the generated practice file if desired.
file_path.unlink(missing_ok=True)

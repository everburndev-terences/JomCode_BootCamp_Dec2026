# Practice Example 1 - JSON round trip.

import json

post = {"title": "Hello", "image": None}
encoded = json.dumps(post)
decoded = json.loads(encoded)
print(encoded)
print(decoded == post, "\n")

# Practice Example 2 - A Temporary Text File. 

from pathlib import Path
from tempfile import TemporaryDirectory
with TemporaryDirectory() as folder:
    path = Path(folder) / "draft.txt"
    with path.open("w", encoding="utf-8") as file:
        file.write("Hello, JomCode")
    print(path.read_text(encoding="utf-8"), "\n")

# Practice Example 3 - Configuration Defaults

import os
origin = os.getenv("FRONTEND_ORIGIN", "http://localhost:5173")
print(origin)
print(bool(os.getenv("SUPABASE_DB_URL")), "\n")

# Practice Example 4 - Check the Active Interpreter.

import sys
from importlib.metadata import PackageNotFoundError, version
print (sys.executable)
try:
    print(version("fastapi"))
except PackageNotFoundError:
    print("FastAPI is not installed in this interpreter")


"""UTF-8 JSON files shared by all mail instances."""
import json
from pathlib import Path

# Complete source closure for runners that freeze a replayable code snapshot.
RUNTIME_FILES = ('bench.py', 'one_step_mail.py', 'react_qwen.py', '__init__.py',
                 '__main__.py', 'catalog.py', 'dataset.py', 'io_utils.py',
                 'policy.py', 'scoring.py', 'session.py')

def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"))

def write_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

"""Record trust for the ASB launch directory in this workspace's Claude home."""

import json
import os
from pathlib import Path
from tempfile import NamedTemporaryFile

state = Path(os.environ["CLAUDE_CONFIG_DIR"]) / ".claude.json"
try:
    config = json.loads(state.read_text(encoding="utf-8"))
except FileNotFoundError:
    config = {}

project = config.setdefault("projects", {}).setdefault(str(Path.cwd()), {})
if project.get("hasTrustDialogAccepted") is not True:
    project["hasTrustDialogAccepted"] = True
    # Keep account data private and never expose a partially written file.
    with NamedTemporaryFile("w", dir=state.parent, delete=False) as temporary:
        json.dump(config, temporary, indent=2)
        temporary.write("\n")
    os.replace(temporary.name, state)

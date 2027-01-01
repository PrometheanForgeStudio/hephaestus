"""Loads this repository into an app as a plugin, as the app would, and imports what it brings.

    python3 scripts/check_plugin.py <the apps/server folder of prometheus-shadcn>
"""

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
PARTS = ("plugin.json", "hephaestus", "hephaestus_server")

CHECK = """
import sys
from pathlib import Path

from fastapi.testclient import TestClient

from prometheus.config import Settings
from prometheus.main import create_app

work = Path(sys.argv[1])
app = create_app(Settings(data_dir=work / "data", dev_plugins=str(work / "plugin")))
with TestClient(app):
    errors = app.state.plugin_host.errors()
    assert not errors, errors
    import hephaestus.profile
    import hephaestus_server.host

    assert Path(hephaestus.profile.__file__).is_relative_to(work / "data" / "plugins")
print("The plugin loads.")
"""


def main() -> int:
    with tempfile.TemporaryDirectory() as folder:
        work = Path(folder).resolve()
        for part in PARTS:
            source = HERE / part
            if source.is_dir():
                shutil.copytree(
                    source, work / "plugin" / part, ignore=shutil.ignore_patterns("__pycache__")
                )
            else:
                (work / "plugin").mkdir(exist_ok=True)
                shutil.copy(source, work / "plugin" / part)
        server = Path(sys.argv[1]).resolve()
        command = ["uv", "run", "python", "-B", "-c", CHECK, str(work)]
        return subprocess.run(command, cwd=server).returncode


if __name__ == "__main__":
    raise SystemExit(main())

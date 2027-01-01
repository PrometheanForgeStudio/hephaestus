"""The engine's server side: runs that outlive the server, workflow files, and their routes.

The engine itself runs as a separate process (`python -m tools`). The app says where it is,
where work happens and what Apollo-like names its files use, with `host.configure`.
"""

from __future__ import annotations


def register(plugin: object) -> None:
    """Loads the plugin. The app adds the routes itself, once it has said what they need
    (`hephaestus_server.host`), so there is nothing to add here."""

"""Server configuration persistence."""

from dataclasses import asdict

import yaml

from ploy.constants import CONFIG_FILE
from ploy.models import ConfigData, DeployUser, RootUser, ServerEntry


def _read_config() -> ConfigData:
    if not CONFIG_FILE.exists():
        return {"servers": []}
    with CONFIG_FILE.open() as f:
        return yaml.safe_load(f) or {"servers": []}


def _write_config(cfg: ConfigData) -> None:
    with CONFIG_FILE.open("w") as f:
        yaml.dump(cfg, f, default_flow_style=False, sort_keys=False, allow_unicode=True)


def save_server(entry: ServerEntry) -> None:
    cfg = _read_config()
    entry_dict = asdict(entry)
    for i, s in enumerate(cfg["servers"]):
        if s["host"] == entry_dict["host"] and s["port"] == entry_dict["port"]:
            cfg["servers"][i] = entry_dict
            _write_config(cfg)
            return
    cfg["servers"].append(entry_dict)
    _write_config(cfg)


def get_servers() -> list[ServerEntry]:
    servers = _read_config().get("servers", [])
    return [
        ServerEntry(
            alias=s["alias"],
            host=s["host"],
            port=s["port"],
            root_user=RootUser(**s["root_user"]),
            deploy_user=DeployUser(**s["deploy_user"]),
            status=s["status"],
        )
        for s in servers
    ]

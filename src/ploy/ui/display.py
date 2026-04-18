"""Console output helpers."""

from ploy.config import get_servers
from ploy.models import ServerEntry


def _format_server(server: ServerEntry) -> str:
    d = server.deploy_user
    return (
        f"\n  [{server.alias}]  {server.host}:{server.port}"
        f"\n    status    {server.status}"
        f"\n    user      {d.username}"
        f"\n    password  {d.password}"
        f"\n    created   {d.created_at}"
    )


def display_credentials(username: str, password: str) -> None:
    print("\n  Setup complete.")
    print(f"  user      {username}")
    print(f"  password  {password}")


def show_servers() -> None:
    servers = get_servers()
    print("\n  -- Configured Servers --------------------")
    if not servers:
        print("  (none configured yet)")
        return
    for s in servers:
        print(_format_server(s))
    print()

"""Interactive prompts for server connection details."""

from dataclasses import dataclass
from getpass import getpass

from ploy.constants import DEFAULT_ROOT_USER, DEFAULT_SSH_PORT


@dataclass(frozen=True)
class ServerPromptResult:
    alias: str
    host: str
    port: int
    user: str
    password: str


def _validate(host: str, port: str, password: str) -> int | None:
    if not host:
        print("  [!] Host is required.")
        return None
    if not password:
        print("  [!] Password is required.")
        return None
    try:
        return int(port)
    except ValueError:
        print("  [!] Port must be a number.")
        return None


def prompt_server() -> ServerPromptResult | None:
    print("\n  -- New Server Setup ----------------------")
    alias = input("  Alias (e.g. prod-1):  ").strip() or "server"
    host = input("  Host (IP or domain):  ").strip()
    port = input("  SSH port [22]:        ").strip() or str(DEFAULT_SSH_PORT)
    user = input("  Root username [root]: ").strip() or DEFAULT_ROOT_USER
    password = getpass("  Root password:        ")

    iport = _validate(host, port, password)
    if iport is None:
        return None

    return ServerPromptResult(
        alias=alias,
        host=host,
        port=iport,
        user=user,
        password=password,
    )

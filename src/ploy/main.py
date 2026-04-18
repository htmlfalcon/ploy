"""Main application entry point."""

import sys
from collections.abc import Callable
from datetime import datetime, timezone

if sys.version_info < (3, 13):
    sys.exit("ploy requires Python 3.13+")

import paramiko

from ploy.config import CONFIG_FILE, save_server
from ploy.credentials import new_password, new_username
from ploy.hardening import SecurityHardening
from ploy.logger import log
from ploy.models import Action, DeployUser, RootUser, ServerEntry
from ploy.provisioning import UserProvisioning
from ploy.ssh import SSHManager
from ploy.ui.display import display_credentials, show_servers
from ploy.ui.menu import pick_action
from ploy.ui.prompts import ServerPromptResult, prompt_server


class ServerSetup:
    """Orchestrate the end-to-end setup of a remote server."""

    def __init__(self, host: str, port: int, root_user: str, root_pass: str) -> None:
        self.host = host
        self.port = port
        self.root_user = root_user
        self.root_pass = root_pass
        self.ssh = SSHManager(host, port, root_user, root_pass)

    def __repr__(self) -> str:
        status = "connected" if self.ssh.is_connected else "disconnected"
        return (
            f"ServerSetup(host={self.host!r}, port={self.port}, "
            f"root_user={self.root_user!r}, status={status})"
        )

    def _setup_deploy_user(self, username: str, password: str) -> None:
        print(f"  Creating deploy user: {username} ...")
        provisioning = UserProvisioning(self.ssh)
        provisioning.create_user(username, password)
        if not provisioning.verify_user(username):
            raise RuntimeError("user verification failed after creation")

    def _perform_setup(self, username: str, password: str) -> None:
        print(f"\n  Connected  ->  {self.host}")
        self._setup_deploy_user(username, password)
        print("  Disabling root SSH login ...")
        SecurityHardening(self.ssh, self.host).disable_root_ssh()

    def run(self, alias: str) -> ServerEntry | None:
        username, password = new_username(), new_password()

        try:
            with self.ssh:
                self._perform_setup(username, password)
        except paramiko.AuthenticationException:
            log.error("auth failed  %s@%s", self.root_user, self.host)
            print("\n  [!] Authentication failed — check credentials.")
            return None
        except paramiko.SSHException as exc:
            log.error("ssh error  %s  %s", self.host, exc)
            print(f"\n  [!] SSH error: {exc}")
            return None
        except RuntimeError as exc:
            log.error("runtime error  %s  %s", self.host, exc)
            print(f"\n  [!] Setup failed: {exc}")
            return None
        except Exception as exc:
            log.exception("unexpected error  %s  %s", self.host, exc)
            print(f"\n  [!] Unexpected error: {exc}")
            return None

        return ServerEntry(
            alias=alias,
            host=self.host,
            port=self.port,
            root_user=RootUser(username=self.root_user, password=self.root_pass),
            deploy_user=DeployUser(
                username=username,
                password=password,
                created_at=datetime.now(timezone.utc).isoformat(),
            ),
            status="configured",
        )


def _handle_list() -> bool:
    show_servers()
    input("  Press enter to continue ...")
    return True


def _handle_setup() -> bool:
    details: ServerPromptResult | None = prompt_server()
    if details:
        setup = ServerSetup(
            host=details.host,
            port=details.port,
            root_user=details.user,
            root_pass=details.password,
        )
        entry = setup.run(details.alias)
        if entry:
            save_server(entry)
            deploy = entry.deploy_user
            display_credentials(deploy.username, deploy.password)
            print(f"  saved  -> {CONFIG_FILE}")
    input("\n  Press enter to continue ...")
    return True


_ACTION_HANDLERS: dict[Action, Callable[[], bool]] = {
    Action.LIST: _handle_list,
    Action.SETUP: _handle_setup,
}


def handle(action: Action) -> bool:
    if action == Action.EXIT:
        return False
    handler = _ACTION_HANDLERS.get(action)
    return handler() if handler else True


def main() -> None:
    try:
        while True:
            if not handle(pick_action()):
                print("\n  bye.\n")
                break
    except KeyboardInterrupt:
        print("\n  bye.\n")


if __name__ == "__main__":
    main()

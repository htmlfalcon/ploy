"""User provisioning on remote servers."""

from ploy.logger import log
from ploy.ssh import SSHManager


class UserProvisioning:
    """Create and verify users on a remote host."""

    def __init__(self, ssh: SSHManager) -> None:
        self.ssh = ssh

    def _sudo_group(self) -> str:
        out, _, _ = self.ssh.exec_command(
            "getent group sudo wheel 2>/dev/null | cut -d: -f1 | head -1"
        )
        return out.strip() or "sudo"

    def create_user(self, username: str, password: str) -> None:
        log.info("creating user  %s", username)
        group = self._sudo_group()
        for cmd in (
            f"useradd -m -s /bin/bash {username}",
            f"echo '{username}:{password}' | chpasswd",
            f"usermod -aG {group} {username}",
        ):
            self.ssh.exec_command_or_raise(cmd)
        log.info("user created  %s  group=%s", username, group)

    def verify_user(self, username: str) -> bool:
        out, _, rc = self.ssh.exec_command(f"id {username}")
        return rc == 0 and username in out

"""SSH hardening on remote servers."""

from ploy.logger import log
from ploy.ssh import SSHManager


class SecurityHardening:
    """Harden SSH configuration on a remote host."""

    def __init__(self, ssh: SSHManager, host: str) -> None:
        self.ssh = ssh
        self.host = host

    def _restart_ssh_service(self) -> None:
        for cmd in (
            "systemctl restart sshd",
            "systemctl restart ssh",
            "service sshd restart",
            "service ssh restart",
        ):
            _, _, rc = self.ssh.exec_command(f"{cmd} 2>/dev/null")
            if rc == 0:
                log.info("ssh service restarted with: %s", cmd)
                return
        log.warning("failed to restart ssh service")

    def _set_root_ssh_config(self) -> None:
        self.ssh.exec_command(
            "sed -i "
            "'s/^#*[[:space:]]*PermitRootLogin.*/PermitRootLogin no/' "
            "/etc/ssh/sshd_config"
        )

    def _ensure_root_ssh_config(self) -> None:
        self.ssh.exec_command(
            "grep -q '^PermitRootLogin' /etc/ssh/sshd_config "
            "|| echo 'PermitRootLogin no' >> /etc/ssh/sshd_config"
        )

    def _verify_root_ssh_config(self) -> None:
        out, _, _ = self.ssh.exec_command("grep '^PermitRootLogin' /etc/ssh/sshd_config")
        if "PermitRootLogin no" not in out:
            raise RuntimeError("Failed to disable root SSH in config")

    def disable_root_ssh(self) -> None:
        log.info("disabling root ssh  %s", self.host)
        self._set_root_ssh_config()
        self._ensure_root_ssh_config()
        self._verify_root_ssh_config()
        self._restart_ssh_service()
        log.info("root ssh disabled  %s", self.host)

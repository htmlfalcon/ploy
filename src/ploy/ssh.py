"""SSH connection management."""

import paramiko

from ploy.constants import SSH_TIMEOUT
from ploy.logger import log


class SSHManager:
    """Manage an SSH connection to a remote server."""

    def __init__(self, host: str, port: int, root_user: str, root_pass: str) -> None:
        self.host = host
        self.port = port
        self.root_user = root_user
        self.root_pass = root_pass
        self._ssh: paramiko.SSHClient | None = None

    @property
    def is_connected(self) -> bool:
        return self._ssh is not None

    def __repr__(self) -> str:
        status = "connected" if self.is_connected else "disconnected"
        return (
            f"SSHManager(host={self.host!r}, port={self.port}, "
            f"root_user={self.root_user!r}, status={status})"
        )

    def connect(self) -> None:
        self._ssh = paramiko.SSHClient()
        self._ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        log.info("connecting  %s@%s:%s", self.root_user, self.host, self.port)
        self._ssh.connect(
            hostname=self.host,
            port=self.port,
            username=self.root_user,
            password=self.root_pass,
            timeout=SSH_TIMEOUT,
        )
        log.info("connected  %s", self.host)

    def close(self) -> None:
        if self._ssh:
            self._ssh.close()
            self._ssh = None

    def __enter__(self) -> "SSHManager":
        self.connect()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb) -> None:
        self.close()

    def exec_command(self, cmd: str) -> tuple[str, str, int]:
        if not self._ssh:
            raise RuntimeError("Not connected to server")
        _, stdout, stderr = self._ssh.exec_command(cmd)
        out = stdout.read().decode().strip()
        err = stderr.read().decode().strip()
        rc = stdout.channel.recv_exit_status()
        log.debug("rc=%s  cmd=%r", rc, cmd)
        if err:
            log.debug("stderr: %s", err)
        return out, err, rc

    def exec_command_or_raise(self, cmd: str) -> str:
        out, err, rc = self.exec_command(cmd)
        if rc != 0:
            raise RuntimeError(f"command failed (rc={rc}): {err}")
        return out

"""Data models."""

from dataclasses import dataclass
from enum import Enum
from typing import TypedDict


@dataclass
class RootUser:
    username: str
    password: str


@dataclass
class DeployUser:
    username: str
    password: str
    created_at: str


@dataclass
class ServerEntry:
    alias: str
    host: str
    port: int
    root_user: RootUser
    deploy_user: DeployUser
    status: str


class ConfigData(TypedDict):
    servers: list[dict]


class Action(Enum):
    SETUP = "setup"
    LIST = "list"
    EXIT = "exit"

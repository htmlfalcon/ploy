"""Secure username and password generation."""

import secrets
import string

from ploy.constants import (
    PASSWORD_LENGTH,
    PASSWORD_SPECIAL_CHARS,
    USERNAME_LENGTH,
    USERNAME_SUFFIX_MAX,
    USERNAME_SUFFIX_MIN,
)


def new_username() -> str:
    letters = string.ascii_lowercase
    suffix_range = USERNAME_SUFFIX_MAX - USERNAME_SUFFIX_MIN + 1
    suffix = str(secrets.randbelow(suffix_range) + USERNAME_SUFFIX_MIN)
    body = "".join(secrets.choice(letters) for _ in range(USERNAME_LENGTH))
    return body + suffix


def new_password(length: int = PASSWORD_LENGTH) -> str:
    length = max(length, 4)
    chars = [
        secrets.choice(string.ascii_lowercase),
        secrets.choice(string.ascii_uppercase),
        secrets.choice(string.digits),
        secrets.choice(PASSWORD_SPECIAL_CHARS),
    ]
    pool = string.ascii_letters + string.digits + PASSWORD_SPECIAL_CHARS
    chars.extend(secrets.choice(pool) for _ in range(length - 4))
    secrets.SystemRandom().shuffle(chars)
    return "".join(chars)

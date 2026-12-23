"""Use a `vf login` sign-in from the Python SDK (ADR-0095 §7, ADR-0147 §4),
so a script needs no credential of its own.

`vf login` keeps each workspace's API base URL in
`<config dir>/vergefold/config.json`, and binds its sign-in to a key in the
OS keystore. This module reads the URL and hands the generated client a
callable that returns an access token:

    from vergefold_login import client

    vergefold = client()          # the default workspace, or client("acme")

The callable runs `vf token --json`, which signs a proof with the key, makes
the exchange and prints a 15-minute access token and when it expires. It keeps
the token and runs `vf` again two minutes before it expires; calls made at once
share one run. `vf` must be installed where a script uses a person's sign-in.
On a server or in CI, give the client an app's credentials instead: then no
`vf` is needed. When the sign-in ends, calls raise `LoginError` until
`vf login` is run again. This module writes nothing. It sends no group: a
person acts as every group they are on (ADR-0144), and a create names its group
in its own body.

Hand-written. The generated SDK is the `vergefold` package beside it.
"""

import json
import os
import subprocess
import threading
import time
from dataclasses import dataclass
from importlib import metadata
from pathlib import Path
from typing import Any, Callable, List, Optional, Tuple

# The SDK gets its next access token this long before the current one expires.
RENEW_BEFORE_SECONDS = 120

# What a missing `vf` says.
NO_VF = (
    "vf is not installed or not on PATH: a script that uses a person's sign-in runs "
    "`vf token` (https://vergefold.com/docs/platform/cli). On a server or in CI, give "
    "the client an app's credentials instead (a client id and secret), which need no vf."
)


class LoginError(Exception):
    """There is no usable sign-in. The message says what to run."""


@dataclass(frozen=True)
class Login:
    """One workspace's sign-in, as `vf login` left it."""

    workspace: str
    # The workspace's API base URL, `https://<slug>.vergefold.com/api/v1`.
    url: str


def _config_dir() -> Path:
    """The directory `vf` keeps its files in: the same rule as `vf` itself."""
    if os.name == "nt":
        base = os.environ.get("APPDATA")
    else:
        base = os.environ.get("XDG_CONFIG_HOME")
        if not base and os.environ.get("HOME"):
            base = os.path.join(os.environ["HOME"], ".config")
    if not base:
        raise LoginError("cannot find a config directory: HOME (or APPDATA) is not set")
    return Path(base) / "vergefold"


def _read(path: Path) -> Any:
    """A JSON file, or `None` when it does not exist."""
    try:
        with open(path, encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return None
    except (OSError, ValueError) as error:
        raise LoginError(f"{path}: {error}") from error


def load(workspace: Optional[str] = None) -> Login:
    """The sign-in for `workspace`, or for the default workspace (the first one signed in to)."""
    directory = _config_dir()
    config = _read(directory / "config.json") or {}
    try:
        name = workspace or config.get("default")
        if not name:
            raise LoginError("not signed in: run `vf login --workspace <slug>`")
        entry = (config.get("workspaces") or {}).get(name)
        if not entry:
            raise LoginError(f"not signed in to {name}: run `vf login --workspace {name}`")
        return Login(workspace=name, url=entry["url"])
    except (AttributeError, KeyError, TypeError) as error:
        raise LoginError(f"{directory}: not the files `vf login` writes: {error!r}") from error


def _run(argv: List[str]) -> Tuple[int, str, str]:
    """Run a program; its exit status, stdout and stderr."""
    try:
        done = subprocess.run(argv, capture_output=True, text=True, timeout=120, stdin=subprocess.DEVNULL)
    except FileNotFoundError as error:
        raise LoginError(NO_VF) from error
    return done.returncode, done.stdout, done.stderr


class AccessToken:
    """A callable that returns a current access token for one sign-in.

    Pass it as the generated client's `token`. It is safe to share between
    threads: one of them runs `vf` and the others wait for it.
    """

    def __init__(
        self,
        login: Login,
        run: Callable[[List[str]], Tuple[int, str, str]] = _run,
        clock: Callable[[], float] = time.time,
        vf: str = "vf",
    ) -> None:
        self._login = login
        self._run = run
        self._clock = clock
        self._vf = vf
        self._lock = threading.Lock()
        self._token: Optional[str] = None
        self._renew_at = 0.0

    def __call__(self) -> str:
        with self._lock:
            if self._token is None or self._clock() >= self._renew_at:
                self._token, expires_at = self._ask_vf()
                self._renew_at = expires_at - RENEW_BEFORE_SECONDS
            return self._token

    def _ask_vf(self) -> Tuple[str, float]:
        """`vf token --json` for this sign-in: an access token and when it expires (Unix seconds)."""
        workspace = self._login.workspace
        status, out, err = self._run([self._vf, "token", "--json", "--workspace", workspace])
        if status != 0:
            # `vf` says what is wrong and what to run: an ended sign-in, a missing key.
            why = err.strip().removeprefix("vf: ") or f"it exited with {status}"
            raise LoginError(f"vf token for {workspace}: {why}")
        try:
            answer = json.loads(out)
        except ValueError:
            answer = None
        token = answer.get("access_token") if isinstance(answer, dict) else None
        expires_at = answer.get("expires_at") if isinstance(answer, dict) else None
        if not isinstance(token, str) or not token:
            raise LoginError(f"vf token for {workspace} printed no access token")
        # An expiry `vf` does not give is now: the token is not kept.
        return token, float(expires_at) if isinstance(expires_at, (int, float)) else 0.0


USER_AGENT = "vergefold-python"


def user_agent() -> str:
    """What a client built here calls itself, which the audit log records:
    the name and the installed package's version, as `vergefold-python/0.1.0`.
    A source checkout is not installed, so it has no version and sends the
    name alone."""
    try:
        return f"{USER_AGENT}/{metadata.version('vergefold')}"
    except metadata.PackageNotFoundError:
        return USER_AGENT


def client(workspace: Optional[str] = None, **options: Any) -> Any:
    """The generated client for `workspace`'s sign-in, or the default workspace's.

    `options` go to the client's
    constructor as they are (`timeout`, `max_retries`, `httpx_client`, more
    `headers`). For the async client, pass the same three arguments to
    `AsyncVergefold` yourself: running `vf` is then a short blocking call
    about every 13 minutes.
    """
    from vergefold import Vergefold

    login = load(workspace)
    headers = dict(options.pop("headers", None) or {})
    # Named, so the audit log tells a script from `vf`. The caller's own wins.
    if not any(name.lower() == "user-agent" for name in headers):
        headers["User-Agent"] = user_agent()
    return Vergefold(base_url=login.url.rstrip("/"), token=AccessToken(login), headers=headers, **options)

"""The live-voice contract features code against: a ticket to join one room, and who hands it out.

A feature never imports the vendor SDK, only this module.
"""

from dataclasses import dataclass
from datetime import datetime
from typing import Protocol


class RoomTokenError(Exception):
    """The vendor failed to build or sign a room token. The message is generic: the vendor's text never leaves here."""


class AgentDispatchError(Exception):
    """The vendor failed to send the agent into a room. The message is generic: the vendor's text never leaves here."""


@dataclass(frozen=True)
class RoomAccess:
    """What a client needs to join: the server URL, a token for one room, the room, and the last moment the token
    is valid for joining (UTC; never later than the token's real expiry)."""

    url: str
    token: str
    room: str
    expires_at: datetime


class RoomTokenIssuer(Protocol):
    def issue(self, room: str, identity: str) -> RoomAccess:
        """A token that lets `identity` join `room` only. Raises `RoomTokenError` when it can't be built."""
        ...


class AgentDispatcher(Protocol):
    def dispatch(self, room: str) -> None:
        """Ask the vendor to send the interviewer agent into `room`, and wait for the answer. Blocking: call it from
        a worker thread, never the event loop. Raises `AgentDispatchError` when it fails or takes too long."""
        ...

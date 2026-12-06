"""Prints a 2-hour join token for a room, to join the spike's room by hand (e.g. https://meet.livekit.io, "Custom").

`uv run --group spike python -m spikes.u8a.u8a_token [room]` (default room: u8a-test).
"""

import sys
from datetime import timedelta

from livekit import api

from spikes.u8a.u8a_config import load_settings


def main() -> None:
    room = sys.argv[1] if len(sys.argv) > 1 else "u8a-test"
    settings = load_settings()
    token = (
        api.AccessToken(settings.livekit_api_key.get_secret_value(), settings.livekit_api_secret.get_secret_value())
        .with_identity("maintainer")
        .with_ttl(timedelta(hours=2))
        .with_grants(api.VideoGrants(room_join=True, room=room))
        .to_jwt()
    )
    print(f"room:  {room}\nurl:   {settings.livekit_url}\ntoken: {token}")


if __name__ == "__main__":
    main()

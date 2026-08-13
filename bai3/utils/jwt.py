import jwt

from datetime import datetime, timedelta, timezone


SECRET_KEY = "jkasjdkajskdjsa"
ALGORITHM = "HS256"

ACCESS_TOKEN_EXPIRE_MINUTES = 30


def create_access_token(
    data: dict,
    expires_minutes: int = ACCESS_TOKEN_EXPIRE_MINUTES
) -> str:

    payload = data.copy()

    expire_time = (
        datetime.now(timezone.utc)
        + timedelta(minutes=expires_minutes)
    )

    payload.update({
        "exp": expire_time
    })

    token = jwt.encode(
        payload,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    return token


def decode_access_token(token: str) -> dict:

    payload = jwt.decode(
        token,
        SECRET_KEY,
        algorithms=[ALGORITHM]
    )

    return payload
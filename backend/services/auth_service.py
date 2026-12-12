import os
from datetime import datetime, timedelta, timezone

import jwt
from pwdlib import PasswordHash

from backend.database import get_connection

password_hash = PasswordHash.recommended()

SECRET_KEY = os.getenv("FIRECAST_SECRET_KEY")
if not SECRET_KEY:
    raise RuntimeError(
        "FIRECAST_SECRET_KEY environment variable is not configured."
    )

ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30


def register_user(name: str, email: str, password: str):
    email = email.strip().lower()
    hashed_password = password_hash.hash(password)

    try:
        with get_connection() as connection:
            cursor = connection.execute(
                """
                INSERT INTO users (name, email, hashed_password)
                VALUES (?, ?, ?)
                """,
                (name.strip(), email, hashed_password),
            )
            connection.commit()

            return {
                "id": cursor.lastrowid,
                "name": name.strip(),
                "email": email,
            }
    except Exception as error:
        if "UNIQUE constraint failed" in str(error):
            raise ValueError("Email is already registered.")
        raise


def authenticate_user(email: str, password: str):
    with get_connection() as connection:
        user = connection.execute(
            "SELECT * FROM users WHERE email = ?",
            (email.strip().lower(),),
        ).fetchone()

    if not user or not password_hash.verify(password, user["hashed_password"]):
        return None

    return {
        "id": user["id"],
        "name": user["name"],
        "email": user["email"],
    }


def create_access_token(user_id: int):
    expires = datetime.now(timezone.utc) + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )

    payload = {
        "sub": str(user_id),
        "exp": expires,
    }

    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


def get_user_from_token(token: str):
    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM],
        )
        user_id = int(payload["sub"])
    except (jwt.InvalidTokenError, KeyError, TypeError, ValueError):
        return None

    with get_connection() as connection:
        user = connection.execute(
            "SELECT id, name, email FROM users WHERE id = ?",
            (user_id,),
        ).fetchone()

    return dict(user) if user else None

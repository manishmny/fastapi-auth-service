from datetime import datetime, timedelta
from typing import Any, Dict, Optional

from jose import JWTError, jwt
from passlib.context import CryptContext

from app.core.config import settings

pwd_context = CryptContext(
    schemes=["pbkdf2_sha256"],
    deprecated="auto",
)

def hash_password(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(plain: str, hashed: str) -> bool:
    return pwd_context.verify(plain, hashed)

def create_access_token(data: dict) -> str:
    expire = datetime.utcnow() + timedelta(
        minutes=settings.access_token_expire_minutes
    )
    payload = {**data, "exp": expire}
    return jwt.encode(payload, settings.secret_key, settings.algorithm)

def decode_token(token: str) -> Optional[Dict[str, Any]]:
    try:
        return jwt.decode(token, settings.secret_key, [settings.algorithm])
    except JWTError:
        return None


def get_token_ttl_seconds(payload: Dict[str, Any]) -> int:
    exp = payload.get("exp")
    if exp is None:
        return settings.access_token_expire_minutes * 60

    if isinstance(exp, datetime):
        exp_timestamp = exp.timestamp()
    else:
        exp_timestamp = float(exp)

    remaining = int(exp_timestamp - datetime.utcnow().timestamp())
    return max(remaining, 1)

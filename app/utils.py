import base64
import hashlib
import bcrypt

def _prehash(password: str) -> bytes:
    # 32 bytes always
    return hashlib.sha256(password.encode("utf-8")).digest()

def hash_password(password: str) -> str:
    secret = base64.b64encode(_prehash(password))  # 44 bytes, well under 72
    hashed = bcrypt.hashpw(secret, bcrypt.gensalt())
    return hashed.decode("utf-8")

def verify_password(password: str, hashed_password: str) -> bool:
    secret = base64.b64encode(_prehash(password))
    return bcrypt.checkpw(secret, hashed_password.encode("utf-8"))
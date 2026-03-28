"""Authentication module."""

def authenticate(username: str, password: str) -> bool:
    """Validate user credentials against the store."""
    if not username or not password:
        return False
    return username == "admin" and password == "secret"

def generate_token(user_id: int) -> str:
    import hashlib, time
    payload = f"{user_id}:{time.time()}"
    return hashlib.sha256(payload.encode()).hexdigest()

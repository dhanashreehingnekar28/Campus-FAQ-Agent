"""Admin authentication: PBKDF2 password hash from environment variables or Streamlit Secrets."""
import hashlib, hmac, os, secrets, sys, time

ITERATIONS = 600_000
MAX_ATTEMPTS, LOCK_SECONDS, SESSION_SECONDS = 5, 300, 30 * 60


def hash_password(password, iterations=ITERATIONS):
    salt = secrets.token_hex(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), bytes.fromhex(salt), iterations).hex()
    return f"pbkdf2_sha256${iterations}${salt}${digest}"


def verify_password(password, stored):
    try:
        kind, iterations, salt, digest = stored.split("$")
        actual = hashlib.pbkdf2_hmac("sha256", password.encode(), bytes.fromhex(salt), int(iterations)).hex()
        return kind == "pbkdf2_sha256" and hmac.compare_digest(actual, digest)
    except (ValueError, AttributeError):
        return False


def setting(name):
    if os.getenv(name):
        return os.getenv(name)
    try:
        import streamlit as st
        return st.secrets.get(name)
    except Exception:
        return None


class Limiter:
    """Locks all logins for a while after repeated failures."""
    def __init__(self):
        self.fails, self.until = 0, 0.0

    def login(self, user, password, now=None):
        now = time.time() if now is None else now
        expected_user, stored = setting("ADMIN_USERNAME"), setting("ADMIN_PASSWORD_HASH")
        if not expected_user or not stored:
            return False, "Admin login is not configured."
        if now < self.until:
            return False, "Too many attempts. Try again in a few minutes."
        ok_user = hmac.compare_digest(user.encode(), str(expected_user).encode())
        ok_pass = verify_password(password, str(stored))
        if ok_user and ok_pass:
            self.fails = 0
            return True, ""
        self.fails += 1
        if self.fails >= MAX_ATTEMPTS:
            self.fails, self.until = 0, now + LOCK_SECONDS
        return False, "Wrong username or password."


if __name__ == "__main__":
    import getpass
    first = getpass.getpass("New admin password (12+ characters): ")
    if len(first) < 12 or first != getpass.getpass("Repeat it: "):
        sys.exit("Passwords must match and have at least 12 characters.")
    print(hash_password(first))

import getpass, re
from pathlib import Path
from auth import hash_password

path = Path(".streamlit/secrets.toml")
path.parent.mkdir(exist_ok=True)
password = getpass.getpass("New admin password (12+ characters): ")
if len(password) < 12 or password != getpass.getpass("Repeat it: "):
    raise SystemExit("Not saved: passwords must match and have 12+ characters.")
old = path.read_text(encoding="utf-8-sig") if path.exists() else ""
keep = [l for l in old.splitlines() if not re.match(r"\s*ADMIN_(USERNAME|PASSWORD_HASH)\s*=", l)]
lines = ['ADMIN_USERNAME = "admin"', f'ADMIN_PASSWORD_HASH = "{hash_password(password)}"'] + keep
path.write_text("\n".join(lines) + "\n", encoding="utf-8")
print("Saved. Username: admin")

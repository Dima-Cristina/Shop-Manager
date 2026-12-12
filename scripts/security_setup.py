import mariadb
import bcrypt
from dotenv import load_dotenv
import os
from cryptography.fernet import Fernet

load_dotenv()
DB_HOST = os.environ.get("DB_HOST")
DB_PORT = int(os.environ.get("DB_PORT", 3307))
DB_NAME = os.environ.get("DB_NAME")
ROOT_USER = os.environ.get("DB_USER")
ROOT_PASS = os.environ.get("DB_PASSWORD")

def load_fernet_key():
    with open("fernet.key", "rb") as f:
        return f.read()

FERNET_KEY = load_fernet_key()
fernet = Fernet(FERNET_KEY)

def encrypt_email(email: str) -> str:
    return fernet.encrypt(email.encode()).decode()

def decrypt_email(token: str) -> str:
    return fernet.decrypt(token.encode()).decode()

def get_root_connection():
    return mariadb.connect(
        host=DB_HOST,
        port=DB_PORT,
        user=ROOT_USER,
        password=ROOT_PASS,
        database=DB_NAME
    )

def hash_password(plain: str) -> str:
    return bcrypt.hashpw(
        plain.encode(),
        bcrypt.gensalt()
    ).decode()

def create_db_users():
    conn = get_root_connection()
    cur = conn.cursor()

    db_users = [
        ("admin", "admin123", "ALL PRIVILEGES"),
        ("manager", "prod123", "SELECT, INSERT"),
        ("operator", "operator123", "SELECT, INSERT, UPDATE"),
        ("support", "support123", "SELECT, DELETE")
    ]

    for username, password, privileges in db_users:
        try:
            cur.execute(f"DROP USER IF EXISTS '{username}'@'%'")
            cur.execute(f"CREATE USER '{username}'@'%' IDENTIFIED BY '{password}'")
            cur.execute(f"GRANT {privileges} ON {DB_NAME}.* TO '{username}'@'%'")
            print(f"[OK] Created DB user: {username}")
        except Exception as e:
            print("Error:", e)

    cur.execute("FLUSH PRIVILEGES")
    conn.commit()
    conn.close()

def encrypt_app_users():
    conn = get_root_connection()
    cur = conn.cursor()

    cur.execute("SELECT id_client, password, mail FROM client")
    rows = cur.fetchall()

    for user_id, pwd, email in rows:
        updated = False

        if not str(pwd).startswith("$2b$"):
            hashed = hash_password(pwd)
            cur.execute(
                "UPDATE client SET password=%s WHERE id_client=%s",
                (hashed, user_id)
            )
            print(f"[UPDATED] User ID {user_id} password encrypted")
            updated = True

        if email and not email.startswith("gAAAA"):
            encrypted_email = encrypt_email(email)
            cur.execute(
                "UPDATE client SET mail=%s WHERE id_client=%s",
                (encrypted_email, user_id)
            )
            print(f"[UPDATED] User ID {user_id} email encrypted")
            updated = True

        if updated:
            conn.commit()

    conn.close()

def main():
    print("\n=== CREATE DB USERS + GRANT ===")
    create_db_users()

    print("\n=== ENCRYPT APP USERS PASSWORDS & EMAILS ===")
    encrypt_app_users()

    print("\n SECURITY SETUP COMPLETED")

if __name__ == "__main__":
    main()

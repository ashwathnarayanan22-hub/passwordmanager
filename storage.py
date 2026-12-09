
import json
import os
import base64

from pathlib import Path

from crypto_utils import encrypt_data, decrypt_data


BASE_DIR = Path(__file__).resolve().parent

VAULT_FILE = BASE_DIR / "data" / "vault.json"


def create_vault(master_password):

    salt = os.urandom(16)

    credentials = {}

    save_vault(credentials, master_password, salt)

    return salt, credentials


def save_vault(credentials, master_password, salt):

    VAULT_FILE.parent.mkdir(parents=True, exist_ok=True)

    json_data = json.dumps(credentials)

    encrypted_data = encrypt_data(
        json_data,
        master_password,
        salt
    )

    vault = {
        "salt": base64.b64encode(salt).decode(),
        "data": encrypted_data
    }

    with open(VAULT_FILE, "w") as file:
        json.dump(vault, file, indent=4)


def load_vault(master_password):

    with open(VAULT_FILE, "r") as file:
        vault = json.load(file)

    salt = base64.b64decode(vault["salt"])

    encrypted_data = vault["data"]

    decrypted_data = decrypt_data(
        encrypted_data,
        master_password,
        salt
    )

    credentials = json.loads(decrypted_data)

    return salt, credentials

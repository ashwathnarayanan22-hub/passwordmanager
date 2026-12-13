import base64
import hashlib

from cryptography.fernet import Fernet


def generate_key(master_password, salt):

    key = hashlib.pbkdf2_hmac(
        "sha256",
        master_password.encode(),
        salt,
        600000
    )

    return base64.urlsafe_b64encode(key)


def encrypt_data(data, master_password, salt):

    key = generate_key(master_password, salt)

    fernet = Fernet(key)

    encrypted_data = fernet.encrypt(data.encode())

    return encrypted_data.decode()


def decrypt_data(encrypted_data, master_password, salt):

    key = generate_key(master_password, salt)
git show ff0246f
    fernet = Fernet(key)

    decrypted_data = fernet.decrypt(
        encrypted_data.encode()
    )

    return decrypted_data.decode()

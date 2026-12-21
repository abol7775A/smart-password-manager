
import os
import base64
import hashlib

from cryptography.fernet import Fernet
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes


def derive_key(master_password, salt):
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=600000,
    )

    key = kdf.derive(master_password.encode())

    return base64.urlsafe_b64encode(key)


def create_vault(master_password):
    salt = os.urandom(16)
    key = derive_key(master_password, salt)

    return salt, Fernet(key)


def unlock_vault(master_password, salt):
    key = derive_key(master_password, salt)
    return Fernet(key)


def encrypt_data(cipher, data):
    return cipher.encrypt(data.encode())


def decrypt_data(cipher, encrypted_data):
    return cipher.decrypt(encrypted_data).decode()


def verify_password(password, stored_hash, salt):
    calculated = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt,
        600000
    )

    return calculated == stored_hash

import secrets
import os
import base64
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

MY_SECRET_DATA = "xxxx-xxxx-xxxx-xxxx-xxxx-xxxx-xxxx-xxxx" 

used_passphrase = "potter-potter-potter-potter-potter"

def derive_key(passphrase: str, salt: bytes) -> bytes:
    kdf = Scrypt(
        salt=salt,
        length=32,
        n=2**14, 
        r=8,     
        p=1,     
    )
    return base64.urlsafe_b64encode(kdf.derive(passphrase.encode()))

def encrypt_data(secret_data, passphrase=None):
    if not passphrase:
        passphrase = generate_passphrase()

    salt = os.urandom(16)
    key = derive_key(passphrase, salt)
    
    f = Fernet(key)
    ciphertext = f.encrypt(secret_data.encode())

    public_payload = base64.urlsafe_b64encode(salt).decode() + ciphertext.decode()
    
    return passphrase, public_payload


final_passphrase, public_string = encrypt_data(MY_SECRET_DATA, passphrase=used_passphrase)

print(f"YOUR PASSPHRASE:  {final_passphrase}")
print(f"PUBLIC STRING:    {public_string}")



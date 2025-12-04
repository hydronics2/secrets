# most online interpreters don't have cryptography
# try https://jupyter.org/try-jupyter/lab/


import base64
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt


passphrase =  "potter-potter-potter-potter-potter"
public_string = "Uhv_EW8Jz_zAX6NcFmmmJQ==gAAAAABpMRcp64_n0h9qu675rfiaLe58sRealwNk7l3t97Lno9k0gqqIKskkofUh3a6Rjy2WFFHYdk3nUFdOcwnj2-gezH3-uW6piNYzD8hYgmf1itW8hEIG-7lTAtgAWZjxQ0AsQJsX"


def derive_key(passphrase: str, salt: bytes) -> bytes:
 
    kdf = Scrypt(
        salt=salt,
        length=32,
        n=2**14,  
        r=8,      
        p=1,     
    )
    return base64.urlsafe_b64encode(kdf.derive(passphrase.encode()))


def decrypt_data(public_payload, passphrase):
 
    salt_b64 = public_payload[:24]
    ciphertext_b64 = public_payload[24:]
    
    salt = base64.urlsafe_b64decode(salt_b64)
    ciphertext = ciphertext_b64.encode()
    
    derived_key = derive_key(passphrase, salt)
    
    f = Fernet(derived_key)
    decrypted_data = f.decrypt(ciphertext).decode()
    return decrypted_data



recovered = decrypt_data(public_string, passphrase)

print(f"RECOVERED: {recovered}")
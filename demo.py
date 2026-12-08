import hashlib
import base64
import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

text = "Hello Cyber Security"
data = text.encode()

# 1. SHA-256 Hashing
sha256_hash = hashlib.sha256(data).hexdigest()

# 2. Base64 Encoding
encoded = base64.b64encode(data).decode()

# 3. AES Encryption
key = AESGCM.generate_key(bit_length=256)
aes = AESGCM(key)
nonce = os.urandom(12)

encrypted = aes.encrypt(nonce, data, None)
decrypted = aes.decrypt(nonce, encrypted, None)

print("Original Text:", text)
print("SHA-256 Hash:", sha256_hash)
print("Base64 Encoded:", encoded)
print("AES Encrypted:", encrypted.hex())
print("AES Decrypted:", decrypted.decode())

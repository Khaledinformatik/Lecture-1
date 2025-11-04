from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding
from cryptography.hazmat.backends import default_backend
import secrets
import base64

# Step 1: Generate a random key (32 bytes for AES-256)
key = secrets.token_bytes(32)  # Random, but for example: key = b'This_is_a_256-bit_key_for_AES!!!'

# Arbitrary string
plaintext = "Hello, world!"

# Step 2: Encrypt
iv = secrets.token_bytes(16)  # Random IV
cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
encryptor = cipher.encryptor()

# Pad the plaintext (PKCS7)
padder = padding.PKCS7(algorithms.AES.block_size).padder()
padded_plaintext = padder.update(plaintext.encode()) + padder.finalize()

ciphertext = encryptor.update(padded_plaintext) + encryptor.finalize()

# Combine IV + ciphertext and base64 for display
encrypted = base64.b64encode(iv + ciphertext)
print("Encrypted (base64):", encrypted)

# Step 3: Decrypt
combined = base64.b64decode(encrypted)
iv = combined[:16]
ciphertext = combined[16:]

cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
decryptor = cipher.decryptor()

padded_plaintext = decryptor.update(ciphertext) + decryptor.finalize()

# Unpad
unpadder = padding.PKCS7(algorithms.AES.block_size).unpadder()
decrypted = unpadder.update(padded_plaintext) + unpadder.finalize()

print("Decrypted:", decrypted.decode())
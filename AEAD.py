import secrets
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

# (1) Generate random key
key = secrets.token_bytes(32)
print("Key (hex):", key.hex())

# Arbitrary plaintext
plaintext = b"Hello, world!"

# Associated data
aad = b"associated data"

# Generate nonce
nonce = secrets.token_bytes(12)  # 96 bits recommended
print("Nonce (hex):", nonce.hex())

print("Plaintext:", plaintext.decode())
print("AAD:", aad.decode())

# (2) Encrypt
aesgcm = AESGCM(key)
ciphertext = aesgcm.encrypt(nonce, plaintext, aad)
print("Ciphertext (hex):", ciphertext.hex())

# (3) Decrypt
decrypted = aesgcm.decrypt(nonce, ciphertext, aad)
print("Decrypted:", decrypted.decode())
print("Verification successful:", decrypted == plaintext)

# (4) Modify ciphertext
modified_ciphertext = bytearray(ciphertext)
modified_ciphertext[0] = modified_ciphertext[0] ^ 1  # flip first bit
modified_ciphertext = bytes(modified_ciphertext)
print("Modified Ciphertext (hex):", modified_ciphertext.hex())

try:
    decrypted_mod = aesgcm.decrypt(nonce, modified_ciphertext, aad)
    print("Decrypted modified:", decrypted_mod.decode())
except Exception as e:
    print("Decryption failed:", str(e))

# (5) Modify AAD
modified_aad = bytearray(aad)
modified_aad[0] = modified_aad[0] ^ 1
modified_aad = bytes(modified_aad)
print("Modified AAD:", modified_aad.decode(errors='replace'))

try:
    decrypted_mod_aad = aesgcm.decrypt(nonce, ciphertext, modified_aad)
    print("Decrypted with mod AAD:", decrypted_mod_aad.decode())
except Exception as e:
    print("Decryption with mod AAD failed:", str(e))
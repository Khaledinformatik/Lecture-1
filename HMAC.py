import secrets
import hmac
import hashlib

# (1) Generate random key
key = secrets.token_bytes(32)
print("Key (hex):", key.hex())

# (2) Arbitrary string
message = b"Arbitrary string for MAC"

# Generate MAC
mac = hmac.new(key, message, hashlib.sha256).digest()
print("MAC (hex):", mac.hex())

# (3) Verify
computed_mac = hmac.new(key, message, hashlib.sha256).digest()
print("Verification:", computed_mac == mac)

# (4) Modify MAC (flip last bit)
modified_mac = bytearray(mac)
modified_mac[-1] = modified_mac[-1] ^ 1  # XOR with 1 to flip the least significant bit
modified_mac = bytes(modified_mac)
print("Modified MAC (hex):", modified_mac.hex())

# Verify modified
computed_mac = hmac.new(key, message, hashlib.sha256).digest()
print("Verification of modified:", computed_mac == modified_mac)


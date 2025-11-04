
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

# Arbitrary inputs
ikm = b"arbitrary input key material"
salt = b"arbitrary salt"
info = b"arbitrary info"
length = 32

# Derive key using HKDF
hkdf = HKDF(
    algorithm=hashes.SHA256(),
    length=length,
    salt=salt,
    info=info,
)
derived_key = hkdf.derive(ikm)
print("Derived Key (hex):", derived_key.hex())
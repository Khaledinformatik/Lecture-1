import hashlib
from pathlib import Path
import os
import sys


def sha3_256_file(path: str) -> str | None:
    """
    Calculates the SHA3-256 fingerprint of a file and returns it as a hexadecimal string.

    Returns None if the file is not found or an error occurs.

    :param path: The path to the file.
    :return: The SHA3-256 hash as a hex string or None.
    """
    h = hashlib.sha3_256()
    file_path = Path(path)

    try:

        with file_path.open("rb") as f:
            # Efficiently read the file in 8 KB chunks
            for chunk in iter(lambda: f.read(8192), b""):
                h.update(chunk)

        return h.hexdigest()

    except FileNotFoundError:
        print(f" FEHLER: File not found at: '{path}'", file=sys.stderr)
        return None
    except Exception as e:
        print(f" ERROR in hashing of '{path}': {e}", file=sys.stderr)
        return None


# ---
TEST_FILE = "test_document.txt"

print("--- SHA3-256 File Integrity Check ---")

# Step 1: Input/Creation of a sample file
try:
    with open(TEST_FILE, "w", encoding="utf-8") as f:
        f.write("This is the original content for the test hash.")
    print(f"1. File created: **'{TEST_FILE}'**")
except IOError as e:
    print(f" ERROR while creating the test file: {e}", file=sys.stderr)
    sys.exit(1)  # Beende das Skript bei Erstellungsfehler

# Step 2: Calculation of the digital fingerprint (original hash)
original_fingerprint: str | None = sha3_256_file(TEST_FILE)

if original_fingerprint:
    print(f"2. Original Fingerprint (SHA3-256): **{original_fingerprint}**")

    # Saving the original for verification
    EXPECTED_HASH = original_fingerprint

    print("\n--- Verifikation ---")

    # **Verification 1: Integrity is intact**
    verify_fingerprint_ok: str | None = sha3_256_file(TEST_FILE)
    if verify_fingerprint_ok == EXPECTED_HASH:
        print(" Verification (Intact): The hash matches.")
    else:
        print("⚠️ Error: The calculated hash does not match the original.")

    # SIMULIERTE MANIPULATION
    print("\n*Simulate file manipulation...*")
    with open(TEST_FILE, "a", encoding="utf-8") as f:
        f.write("Manipulated addition.")

        # **Verification 2: Integrity is compromised**
    verify_fingerprint_tampered: str | None = sha3_256_file(TEST_FILE)
    if verify_fingerprint_tampered and verify_fingerprint_tampered != EXPECTED_HASH:
        print(f" Verification: Hash does NOT match.")
        print(f"   Original: {EXPECTED_HASH}")
        print(f"   Current:  {verify_fingerprint_tampered}")
    else:
        print("⚠️ Warning: The hash has not changed after manipulation.")

# CLEANUP
print("\n--- Cleanup ---")
try:
    os.remove(TEST_FILE)
    print(f" TestFile **'{TEST_FILE}'** successfully deleted.")
except OSError as e:
    print(f" Warning: Error deleting test file: {e}")
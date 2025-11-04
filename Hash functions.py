import hashlib
from pathlib import Path
import os
import sys


def sha3_256_file(path: str) -> str | None:
    """
    Berechnet den SHA3-256 Fingerprint einer Datei und gibt ihn als Hex-String zurück.
    Gibt None zurück, wenn die Datei nicht gefunden wird oder ein Fehler auftritt.

    :param path: Der Pfad zur Datei.
    :return: Der SHA3-256 Hash als Hex-String oder None.
    """
    h = hashlib.sha3_256()
    file_path = Path(path)

    try:
        # Öffnen der Datei im Binär-Lesemodus ('rb')
        with file_path.open("rb") as f:
            # Effizientes Lesen der Datei in 8 KB Chunks
            for chunk in iter(lambda: f.read(8192), b""):
                h.update(chunk)

        return h.hexdigest()

    except FileNotFoundError:
        print(f"❌ FEHLER: Datei nicht gefunden unter: '{path}'", file=sys.stderr)
        return None
    except Exception as e:
        print(f"❌ FEHLER beim Hashen von '{path}': {e}", file=sys.stderr)
        return None


# --- Haupt-Logik zur Demonstration ---
TEST_FILE = "test_document.txt"

print("--- SHA3-256 File Integrity Check ---")

# Schritt 1: Input/Erstellung einer Beispieldatei
try:
    with open(TEST_FILE, "w", encoding="utf-8") as f:
        f.write("Dies ist der originale Inhalt für den Test-Hash.")
    print(f"1. Datei erstellt: **'{TEST_FILE}'**")
except IOError as e:
    print(f"❌ FEHLER beim Erstellen der Testdatei: {e}", file=sys.stderr)
    sys.exit(1)  # Beende das Skript bei Erstellungsfehler

# Schritt 2: Berechnung des digitalen Fingerabdrucks (Original-Hash)
original_fingerprint: str | None = sha3_256_file(TEST_FILE)

if original_fingerprint:
    print(f"2. Original Fingerprint (SHA3-256): **{original_fingerprint}**")

    # Speichern des Originals für die Verifikation
    EXPECTED_HASH = original_fingerprint

    print("\n--- Verifikation ---")

    # **Verifikation 1: Integrität ist intakt**
    verify_fingerprint_ok: str | None = sha3_256_file(TEST_FILE)
    if verify_fingerprint_ok == EXPECTED_HASH:
        print("✅ Verifikation (Intakt): Der Hash stimmt überein.")
    else:
        print("⚠️ Fehler: Der berechnete Hash stimmt nicht mit dem Original überein.")

    # SIMULIERTE MANIPULATION
    print("\n*Simuliere Manipulation der Datei...*")
    with open(TEST_FILE, "a", encoding="utf-8") as f:
        f.write(" Manipulierter Zusatz.")

        # **Verifikation 2: Integrität ist kompromittiert**
    verify_fingerprint_tampered: str | None = sha3_256_file(TEST_FILE)
    if verify_fingerprint_tampered and verify_fingerprint_tampered != EXPECTED_HASH:
        print(f"❌ Verifikation (Manipuliert): Hash stimmt NICHT überein (Original und Neu sind verschieden).")
        print(f"   Original: {EXPECTED_HASH}")
        print(f"   Aktuell:  {verify_fingerprint_tampered}")
    else:
        print("⚠️ Warnung: Hash hat sich nach Manipulation nicht geändert (unwahrscheinlich).")

# OPTIONALE BEREINIGUNG
print("\n--- Bereinigung ---")
try:
    os.remove(TEST_FILE)
    print(f"☑️ Testdatei **'{TEST_FILE}'** erfolgreich gelöscht.")
except OSError as e:
    print(f"⚠️ Warnung: Fehler beim Löschen der Testdatei: {e}")
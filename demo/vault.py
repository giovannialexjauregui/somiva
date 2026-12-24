"""The vault: one encrypted file on your own computer.

The records live in a small SQLite database. The whole database is locked with
AES-256-GCM. It is only ever unlocked in memory, never written to disk unlocked.
"""
import json
import os
import sqlite3
from pathlib import Path

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

HERE = Path(__file__).resolve().parent
VAULT = HERE / "vault.locked"
KEY = HERE / "vault.key"
HEADER = b"DEMOVAULT1"

TABLE = """CREATE TABLE records (
  record_id TEXT PRIMARY KEY, day TEXT NOT NULL, metric TEXT NOT NULL,
  value REAL, unit TEXT NOT NULL, quality TEXT NOT NULL, provenance TEXT NOT NULL)"""


class VaultError(Exception):
    pass


def lock(records, vault=VAULT, key_file=KEY):
    """Write records into a new locked vault, with a new key."""
    db = sqlite3.connect(":memory:")
    db.execute(TABLE)
    db.executemany(
        "INSERT INTO records VALUES (:record_id,:day,:metric,:value,:unit,:quality,:provenance)", records)
    db.commit()
    plain = db.serialize()
    db.close()
    key = AESGCM.generate_key(bit_length=256)
    nonce = os.urandom(12)
    Path(key_file).write_text(key.hex())
    Path(vault).write_bytes(HEADER + nonce + AESGCM(key).encrypt(nonce, plain, HEADER))


def unlock(vault=VAULT, key_file=KEY):
    """Open the vault in memory. Fails if the key is wrong or the file was changed."""
    try:
        blob, key = Path(vault).read_bytes(), bytes.fromhex(Path(key_file).read_text().strip())
    except (FileNotFoundError, ValueError) as e:
        raise VaultError("The vault or its key is missing. Run build_vault.py first.") from e
    n = len(HEADER)
    try:
        plain = AESGCM(key).decrypt(blob[n:n + 12], blob[n + 12:], HEADER)
    except (InvalidTag, ValueError) as e:
        raise VaultError("This key does not open this vault, or the vault file was changed.") from e
    db = sqlite3.connect(":memory:", check_same_thread=False)
    db.deserialize(plain)
    db.row_factory = sqlite3.Row
    return db


def read_events(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]

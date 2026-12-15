"""Shared utilities for scientific data ingestion."""

import hashlib
from pathlib import Path


def calculate_file_checksum(file_path: str | Path) -> str:
    """Calculate the SHA-256 checksum of a file.

    Reads the file in chunks to avoid loading large datasets into memory.
    """
    path = Path(file_path)
    sha256 = hashlib.sha256()

    with path.open("rb") as file:
        for chunk in iter(lambda: file.read(8192), b""):
            sha256.update(chunk)

    return sha256.hexdigest()

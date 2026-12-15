import hashlib

from scipipe.ingestion.file_utils import calculate_file_checksum


def test_calculate_file_checksum(tmp_path):
    file_path = tmp_path / "sample.txt"
    content = b"SciPipe scientific data processing"

    file_path.write_bytes(content)

    expected_checksum = hashlib.sha256(content).hexdigest()

    assert calculate_file_checksum(file_path) == expected_checksum


def test_calculate_file_checksum_empty_file(tmp_path):
    file_path = tmp_path / "empty.txt"
    file_path.write_bytes(b"")

    expected_checksum = hashlib.sha256(b"").hexdigest()

    assert calculate_file_checksum(file_path) == expected_checksum

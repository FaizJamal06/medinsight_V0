import hashlib
import os
from pathlib import Path
from typing import BinaryIO
from app.core.config import settings
from app.core.security import encrypt_data


def validate_file_extension(filename: str) -> bool:
    """Validate file extension."""
    ext = Path(filename).suffix.lower()
    return ext in settings.ALLOWED_EXTENSIONS


def validate_file_size(file_size: int) -> bool:
    """Validate file size."""
    return file_size <= settings.MAX_FILE_SIZE


def calculate_file_hash(file_content: bytes) -> str:
    """Calculate SHA-256 hash of file."""
    return hashlib.sha256(file_content).hexdigest()


def save_encrypted_file(file_content: bytes, filename: str) -> tuple[str, str]:
    """Save file with encryption and return path and hash."""
    # Create upload directory if it doesn't exist
    os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
    
    # Calculate hash
    file_hash = calculate_file_hash(file_content)
    
    # Encrypt file content
    encrypted_content = encrypt_data(file_content)
    
    # Save encrypted file
    file_path = os.path.join(settings.UPLOAD_DIR, f"{file_hash}_{filename}")
    with open(file_path, "wb") as f:
        f.write(encrypted_content)
    
    return file_path, file_hash


def get_mime_type(filename: str) -> str:
    """Get MIME type from filename."""
    ext = Path(filename).suffix.lower()
    mime_types = {
        ".pdf": "application/pdf",
        ".txt": "text/plain",
        ".hl7": "text/plain",
        ".docx": "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        ".json": "application/json",
        ".xml": "application/xml",
    }
    return mime_types.get(ext, "application/octet-stream")


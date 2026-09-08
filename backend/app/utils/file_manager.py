import hashlib
import os
import uuid
from pathlib import Path

from fastapi import UploadFile
from PIL import Image as PILImage


class FileManager:

    # ==========================================================
    # Allowed Extensions
    # ==========================================================

    ALLOWED_EXTENSIONS = {
        ".jpg",
        ".jpeg",
        ".png",
        ".bmp",
        ".tif",
        ".tiff"
    }

    # ==========================================================
    # Create Folder
    # ==========================================================

    @staticmethod
    def create_directory(
        directory: str
    ):

        Path(directory).mkdir(
            parents=True,
            exist_ok=True
        )

    # ==========================================================
    # Get Extension
    # ==========================================================

    @staticmethod
    def get_extension(
        filename: str
    ) -> str:

        return os.path.splitext(
            filename
        )[1].lower()

    # ==========================================================
    # Check Extension
    # ==========================================================

    @classmethod
    def is_allowed_extension(
        cls,
        filename: str
    ) -> bool:

        extension = cls.get_extension(
            filename
        )

        return extension in cls.ALLOWED_EXTENSIONS

    # ==========================================================
    # Generate Unique Filename
    # ==========================================================

    @staticmethod
    def generate_filename(
        extension: str
    ) -> str:

        return f"{uuid.uuid4()}{extension}"

    # ==========================================================
    # Read File Bytes
    # ==========================================================

    @staticmethod
    def read_bytes(
        image_file: UploadFile
    ) -> bytes:

        return image_file.file.read()

    # ==========================================================
    # SHA256
    # ==========================================================

    @staticmethod
    def calculate_checksum(
        image_bytes: bytes
    ) -> str:

        return hashlib.sha256(
            image_bytes
        ).hexdigest()

    # ==========================================================
    # Save File
    # ==========================================================

    @staticmethod
    def save_file(
        image_bytes: bytes,
        storage_path: str
    ):

        with open(
            storage_path,
            "wb"
        ) as file:

            file.write(image_bytes)

    # ==========================================================
    # Delete File
    # ==========================================================

    @staticmethod
    def delete_file(
        storage_path: str
    ):

        if os.path.exists(storage_path):

            os.remove(storage_path)

    # ==========================================================
    # Image Size
    # ==========================================================

    @staticmethod
    def get_image_size(
        storage_path: str
    ) -> tuple[int, int]:

        with PILImage.open(storage_path) as image:

            return image.width, image.height
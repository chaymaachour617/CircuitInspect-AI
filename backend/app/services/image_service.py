import os

from fastapi import UploadFile

from app.models.image import Image
from app.repositories.image_repository import ImageRepository
from app.schemas.image_schema import ImageCreate
from app.utils.file_manager import FileManager


class ImageService:

    def __init__(
        self,
        repository: ImageRepository
    ):
        self.repository = repository

    # ==========================================================
    # CREATE IMAGE
    # ==========================================================

    def create_image(
        self,
        image_data: ImageCreate,
        image_file: UploadFile
    ) -> Image:

        # ---------------------------------------
        # Validate extension
        # ---------------------------------------

        if not FileManager.is_allowed_extension(
            image_file.filename
        ):
            raise ValueError(
                "Unsupported image format."
            )

        # ---------------------------------------
        # Read image bytes
        # ---------------------------------------

        image_bytes = FileManager.read_bytes(
            image_file
        )

        # ---------------------------------------
        # Calculate checksum
        # ---------------------------------------

        checksum = FileManager.calculate_checksum(
            image_bytes
        )

        existing_image = self.repository.get_by_checksum(
            checksum
        )

        if existing_image:
            raise ValueError(
                "Image already exists."
            )

        # ---------------------------------------
        # Create upload directory
        # ---------------------------------------

        upload_directory = os.path.join(
            "uploads",
            image_data.image_type.value.lower()
        )

        FileManager.create_directory(
            upload_directory
        )

        # ---------------------------------------
        # Generate filename
        # ---------------------------------------

        extension = FileManager.get_extension(
            image_file.filename
        )

        filename = FileManager.generate_filename(
            extension
        )

        storage_path = os.path.join(
            upload_directory,
            filename
        )

        # ---------------------------------------
        # Save file
        # ---------------------------------------

        FileManager.save_file(
            image_bytes=image_bytes,
            storage_path=storage_path
        )

        # ---------------------------------------
        # Get image size
        # ---------------------------------------

        width, height = FileManager.get_image_size(
            storage_path
        )

        # ---------------------------------------
        # Create Image object
        # ---------------------------------------

        image = Image(

            filename=filename,

            original_filename=image_file.filename,

            extension=extension,

            mime_type=image_file.content_type,

            file_size=len(image_bytes),

            width=width,

            height=height,

            checksum=checksum,

            storage_path=storage_path,

            image_type=image_data.image_type,

            is_active=True
        )

        return self.repository.create(image)

    # ==========================================================
    # GET ALL
    # ==========================================================

    def get_all_images(self):

        return self.repository.get_all()

    # ==========================================================
    # GET ACTIVE
    # ==========================================================

    def get_active_images(self):

        return self.repository.get_active_images()

    # ==========================================================
    # GET BY ID
    # ==========================================================

    def get_image_by_id(
        self,
        image_id: int
    ):

        image = self.repository.get_by_id(
            image_id
        )

        if image is None:
            raise ValueError(
                "Image not found."
            )

        return image

    # ==========================================================
    # DELETE
    # ==========================================================

    def delete_image(
        self,
        image_id: int
    ):

        image = self.repository.get_by_id(
            image_id
        )

        if image is None:
            raise ValueError(
                "Image not found."
            )

        # Delete file from disk
        FileManager.delete_file(
            image.storage_path
        )

        # Soft delete in database
        return self.repository.delete(image)
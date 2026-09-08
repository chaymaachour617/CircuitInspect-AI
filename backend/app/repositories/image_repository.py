from sqlalchemy.orm import Session

from app.models.image import Image, ImageType


class ImageRepository:

    def __init__(self, db: Session):
        self.db = db

    # ==========================================================
    # CREATE
    # ==========================================================

    def create(
        self,
        image: Image
    ) -> Image:

        self.db.add(image)
        self.db.commit()
        self.db.refresh(image)

        return image

    # ==========================================================
    # GET ALL
    # ==========================================================

    def get_all(self):

        return self.db.query(Image).all()

    # ==========================================================
    # GET ACTIVE IMAGES
    # ==========================================================

    def get_active_images(self):

        return (
            self.db.query(Image)
            .filter(Image.is_active == True)
            .all()
        )

    # ==========================================================
    # GET BY ID
    # ==========================================================

    def get_by_id(
        self,
        image_id: int
    ):

        return (
            self.db.query(Image)
            .filter(Image.id == image_id)
            .first()
        )

    # ==========================================================
    # GET BY FILENAME
    # ==========================================================

    def get_by_filename(
        self,
        filename: str
    ):

        return (
            self.db.query(Image)
            .filter(Image.filename == filename)
            .first()
        )

    # ==========================================================
    # GET BY CHECKSUM
    # ==========================================================

    def get_by_checksum(
        self,
        checksum: str
    ):

        return (
            self.db.query(Image)
            .filter(Image.checksum == checksum)
            .first()
        )

    # ==========================================================
    # GET BY IMAGE TYPE
    # ==========================================================

    def get_by_image_type(
        self,
        image_type: ImageType
    ):

        return (
            self.db.query(Image)
            .filter(Image.image_type == image_type)
            .all()
        )

    # ==========================================================
    # UPDATE
    # ==========================================================

    def update(
        self,
        image: Image
    ):

        self.db.commit()
        self.db.refresh(image)

        return image

    # ==========================================================
    # DELETE (Soft Delete)
    # ==========================================================

    def delete(
        self,
        image: Image
    ):

        image.is_active = False

        self.db.commit()

        self.db.refresh(image)

        return image

    # ==========================================================
    # HARD DELETE
    # ==========================================================

    def hard_delete(
        self,
        image: Image
    ):

        self.db.delete(image)

        self.db.commit()
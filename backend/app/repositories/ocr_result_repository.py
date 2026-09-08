from sqlalchemy.orm import Session

from app.models.ocr_result import OCRResult
from app.schemas.ocr_result import (
    OCRResultCreate,
    OCRResultUpdate,
)


class OCRResultRepository:

    @staticmethod
    def create(
        db: Session,
        ocr_result_data: OCRResultCreate
    ):
        ocr_result = OCRResult(
            **ocr_result_data.model_dump()
        )

        db.add(ocr_result)
        db.commit()
        db.refresh(ocr_result)

        return ocr_result

    @staticmethod
    def get_by_id(
        db: Session,
        ocr_result_id: int
    ):
        return (
            db.query(OCRResult)
            .filter(
                OCRResult.id == ocr_result_id
            )
            .first()
        )

    @staticmethod
    def get_all(
        db: Session
    ):
        return db.query(OCRResult).all()

    @staticmethod
    def get_by_inspection(
        db: Session,
        inspection_id: int
    ):
        return (
            db.query(OCRResult)
            .filter(
                OCRResult.inspection_id == inspection_id
            )
            .all()
        )

    @staticmethod
    def update(
        db: Session,
        ocr_result_id: int,
        ocr_result_data: OCRResultUpdate
    ):
        ocr_result = (
            db.query(OCRResult)
            .filter(
                OCRResult.id == ocr_result_id
            )
            .first()
        )

        if ocr_result is None:
            return None

        update_data = ocr_result_data.model_dump(
            exclude_unset=True
        )

        for key, value in update_data.items():
            setattr(ocr_result, key, value)

        db.commit()
        db.refresh(ocr_result)

        return ocr_result

    @staticmethod
    def delete(
        db: Session,
        ocr_result_id: int
    ):
        ocr_result = (
            db.query(OCRResult)
            .filter(
                OCRResult.id == ocr_result_id
            )
            .first()
        )

        if ocr_result is None:
            return False

        db.delete(ocr_result)
        db.commit()

        return True
from sqlalchemy.orm import Session

from app.repositories.inspection_repository import InspectionRepository
from app.repositories.ocr_result_repository import OCRResultRepository
from app.schemas.ocr_result import (
    OCRResultCreate,
    OCRResultUpdate,
)


class OCRResultService:

    @staticmethod
    def create_ocr_result(
        db: Session,
        ocr_result_data: OCRResultCreate
    ):
        inspection = InspectionRepository.get_by_id(
            db,
            ocr_result_data.inspection_id
        )

        if inspection is None:
            raise ValueError("Inspection not found.")

        return OCRResultRepository.create(
            db,
            ocr_result_data
        )

    @staticmethod
    def get_ocr_result(
        db: Session,
        ocr_result_id: int
    ):
        return OCRResultRepository.get_by_id(
            db,
            ocr_result_id
        )

    @staticmethod
    def get_all_ocr_results(
        db: Session
    ):
        return OCRResultRepository.get_all(db)

    @staticmethod
    def get_ocr_results_by_inspection(
        db: Session,
        inspection_id: int
    ):
        return OCRResultRepository.get_by_inspection(
            db,
            inspection_id
        )

    @staticmethod
    def update_ocr_result(
        db: Session,
        ocr_result_id: int,
        ocr_result_data: OCRResultUpdate
    ):
        return OCRResultRepository.update(
            db,
            ocr_result_id,
            ocr_result_data
        )

    @staticmethod
    def delete_ocr_result(
        db: Session,
        ocr_result_id: int
    ):
        return OCRResultRepository.delete(
            db,
            ocr_result_id
        )
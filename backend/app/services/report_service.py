from sqlalchemy.orm import Session

from app.repositories.report_repository import ReportRepository
from app.repositories.inspection_repository import InspectionRepository
from app.schemas.report import (
    ReportCreate,
    ReportUpdate,
)


class ReportService:

    @staticmethod
    def create_report(
        db: Session,
        report_data: ReportCreate
    ):
        # Vérifier que l'inspection existe
        inspection = InspectionRepository.get_by_id(
            db,
            report_data.inspection_id
        )

        if inspection is None:
            raise ValueError("Inspection not found.")

        # Vérifier qu'un rapport n'existe pas déjà
        existing_report = ReportRepository.get_by_inspection(
            db,
            report_data.inspection_id
        )

        if existing_report is not None:
            raise ValueError(
                "A report already exists for this inspection."
            )

        return ReportRepository.create(
            db,
            report_data
        )

    @staticmethod
    def get_report(
        db: Session,
        report_id: int
    ):
        return ReportRepository.get_by_id(
            db,
            report_id
        )

    @staticmethod
    def get_all_reports(
        db: Session
    ):
        return ReportRepository.get_all(db)

    @staticmethod
    def get_report_by_inspection(
        db: Session,
        inspection_id: int
    ):
        return ReportRepository.get_by_inspection(
            db,
            inspection_id
        )

    @staticmethod
    def update_report(
        db: Session,
        report_id: int,
        report_data: ReportUpdate
    ):
        return ReportRepository.update(
            db,
            report_id,
            report_data
        )

    @staticmethod
    def delete_report(
        db: Session,
        report_id: int
    ):
        return ReportRepository.delete(
            db,
            report_id
        )
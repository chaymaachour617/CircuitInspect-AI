from sqlalchemy.orm import Session

from app.models.report import Report
from app.schemas.report import (
    ReportCreate,
    ReportUpdate,
)


class ReportRepository:

    @staticmethod
    def create(
        db: Session,
        report_data: ReportCreate
    ):
        report = Report(
            **report_data.model_dump()
        )

        db.add(report)
        db.commit()
        db.refresh(report)

        return report

    @staticmethod
    def get_by_id(
        db: Session,
        report_id: int
    ):
        return (
            db.query(Report)
            .filter(
                Report.id == report_id
            )
            .first()
        )

    @staticmethod
    def get_by_inspection(
        db: Session,
        inspection_id: int
    ):
        return (
            db.query(Report)
            .filter(
                Report.inspection_id == inspection_id
            )
            .first()
        )

    @staticmethod
    def get_all(
        db: Session
    ):
        return db.query(Report).all()

    @staticmethod
    def update(
        db: Session,
        report_id: int,
        report_data: ReportUpdate
    ):
        report = (
            db.query(Report)
            .filter(
                Report.id == report_id
            )
            .first()
        )

        if report is None:
            return None

        update_data = report_data.model_dump(
            exclude_unset=True
        )

        for key, value in update_data.items():
            setattr(report, key, value)

        db.commit()
        db.refresh(report)

        return report

    @staticmethod
    def delete(
        db: Session,
        report_id: int
    ):
        report = (
            db.query(Report)
            .filter(
                Report.id == report_id
            )
            .first()
        )

        if report is None:
            return False

        db.delete(report)
        db.commit()

        return True
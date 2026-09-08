from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.schemas.report import (
    ReportCreate,
    ReportUpdate,
    ReportResponse,
)
from app.services.report_service import ReportService

router = APIRouter(
    prefix="/reports",
    tags=["Reports"]
)


@router.post(
    "/",
    response_model=ReportResponse,
    status_code=201
)
def create_report(
    report_data: ReportCreate,
    db: Session = Depends(get_db)
):
    try:
        return ReportService.create_report(
            db,
            report_data
        )

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


@router.get(
    "/",
    response_model=list[ReportResponse]
)
def get_all_reports(
    db: Session = Depends(get_db)
):
    return ReportService.get_all_reports(db)


@router.get(
    "/{report_id}",
    response_model=ReportResponse
)
def get_report(
    report_id: int,
    db: Session = Depends(get_db)
):
    report = ReportService.get_report(
        db,
        report_id
    )

    if report is None:
        raise HTTPException(
            status_code=404,
            detail="Report not found."
        )

    return report


@router.get(
    "/inspection/{inspection_id}",
    response_model=ReportResponse
)
def get_report_by_inspection(
    inspection_id: int,
    db: Session = Depends(get_db)
):
    report = ReportService.get_report_by_inspection(
        db,
        inspection_id
    )

    if report is None:
        raise HTTPException(
            status_code=404,
            detail="Report not found."
        )

    return report


@router.put(
    "/{report_id}",
    response_model=ReportResponse
)
def update_report(
    report_id: int,
    report_data: ReportUpdate,
    db: Session = Depends(get_db)
):
    report = ReportService.update_report(
        db,
        report_id,
        report_data
    )

    if report is None:
        raise HTTPException(
            status_code=404,
            detail="Report not found."
        )

    return report


@router.delete("/{report_id}")
def delete_report(
    report_id: int,
    db: Session = Depends(get_db)
):
    deleted = ReportService.delete_report(
        db,
        report_id
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Report not found."
        )

    return {
        "message": "Report deleted successfully."
    }
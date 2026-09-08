from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.schemas.inspection import (
    InspectionCreate,
    InspectionUpdate,
    InspectionResponse,
)
from app.services.inspection_service import InspectionService

router = APIRouter(
    prefix="/inspections",
    tags=["Inspections"]
)


@router.post(
    "/",
    response_model=InspectionResponse,
    status_code=201
)
def create_inspection(
    inspection_data: InspectionCreate,
    db: Session = Depends(get_db)
):
    try:
        return InspectionService.create_inspection(
            db,
            inspection_data
        )

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


@router.get(
    "/",
    response_model=list[InspectionResponse]
)
def get_all_inspections(
    db: Session = Depends(get_db)
):
    return InspectionService.get_all_inspections(db)


@router.get(
    "/{inspection_id}",
    response_model=InspectionResponse
)
def get_inspection(
    inspection_id: int,
    db: Session = Depends(get_db)
):
    inspection = InspectionService.get_inspection(
        db,
        inspection_id
    )

    if inspection is None:
        raise HTTPException(
            status_code=404,
            detail="Inspection not found."
        )

    return inspection


@router.put(
    "/{inspection_id}",
    response_model=InspectionResponse
)
def update_inspection(
    inspection_id: int,
    inspection_data: InspectionUpdate,
    db: Session = Depends(get_db)
):
    inspection = InspectionService.update_inspection(
        db,
        inspection_id,
        inspection_data
    )

    if inspection is None:
        raise HTTPException(
            status_code=404,
            detail="Inspection not found."
        )

    return inspection


@router.delete("/{inspection_id}")
def delete_inspection(
    inspection_id: int,
    db: Session = Depends(get_db)
):
    deleted = InspectionService.delete_inspection(
        db,
        inspection_id
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Inspection not found."
        )

    return {
        "message": "Inspection deleted successfully."
    }
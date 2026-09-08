from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.schemas.defect import (
    DefectCreate,
    DefectUpdate,
    DefectResponse,
)
from app.services.defect_service import DefectService

router = APIRouter(
    prefix="/defects",
    tags=["Defects"]
)


@router.post(
    "/",
    response_model=DefectResponse,
    status_code=201
)
def create_defect(
    defect_data: DefectCreate,
    db: Session = Depends(get_db)
):
    try:
        return DefectService.create_defect(
            db,
            defect_data
        )

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


@router.get(
    "/",
    response_model=list[DefectResponse]
)
def get_all_defects(
    db: Session = Depends(get_db)
):
    return DefectService.get_all_defects(db)


@router.get(
    "/{defect_id}",
    response_model=DefectResponse
)
def get_defect(
    defect_id: int,
    db: Session = Depends(get_db)
):
    defect = DefectService.get_defect(
        db,
        defect_id
    )

    if defect is None:
        raise HTTPException(
            status_code=404,
            detail="Defect not found."
        )

    return defect


@router.get(
    "/inspection/{inspection_id}",
    response_model=list[DefectResponse]
)
def get_defects_by_inspection(
    inspection_id: int,
    db: Session = Depends(get_db)
):
    return DefectService.get_defects_by_inspection(
        db,
        inspection_id
    )


@router.get(
    "/component/{component_id}",
    response_model=list[DefectResponse]
)
def get_defects_by_component(
    component_id: int,
    db: Session = Depends(get_db)
):
    return DefectService.get_defects_by_component(
        db,
        component_id
    )


@router.put(
    "/{defect_id}",
    response_model=DefectResponse
)
def update_defect(
    defect_id: int,
    defect_data: DefectUpdate,
    db: Session = Depends(get_db)
):
    defect = DefectService.update_defect(
        db,
        defect_id,
        defect_data
    )

    if defect is None:
        raise HTTPException(
            status_code=404,
            detail="Defect not found."
        )

    return defect


@router.delete("/{defect_id}")
def delete_defect(
    defect_id: int,
    db: Session = Depends(get_db)
):
    deleted = DefectService.delete_defect(
        db,
        defect_id
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Defect not found."
        )

    return {
        "message": "Defect deleted successfully."
    }
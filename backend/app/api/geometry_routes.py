from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.schemas.geometry import (
    GeometryCreate,
    GeometryUpdate,
    GeometryResponse,
)
from app.services.geometry_service import GeometryService

router = APIRouter(
    prefix="/geometries",
    tags=["Geometry"]
)


@router.post(
    "/",
    response_model=GeometryResponse,
    status_code=201
)
def create_geometry(
    geometry_data: GeometryCreate,
    db: Session = Depends(get_db)
):
    try:
        return GeometryService.create_geometry(
            db,
            geometry_data
        )
    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


@router.get(
    "/",
    response_model=list[GeometryResponse]
)
def get_all_geometries(
    db: Session = Depends(get_db)
):
    return GeometryService.get_all_geometries(db)


@router.get(
    "/{geometry_id}",
    response_model=GeometryResponse
)
def get_geometry(
    geometry_id: int,
    db: Session = Depends(get_db)
):
    geometry = GeometryService.get_geometry(
        db,
        geometry_id
    )

    if geometry is None:
        raise HTTPException(
            status_code=404,
            detail="Geometry not found."
        )

    return geometry


@router.put(
    "/{geometry_id}",
    response_model=GeometryResponse
)
def update_geometry(
    geometry_id: int,
    geometry_data: GeometryUpdate,
    db: Session = Depends(get_db)
):
    geometry = GeometryService.update_geometry(
        db,
        geometry_id,
        geometry_data
    )

    if geometry is None:
        raise HTTPException(
            status_code=404,
            detail="Geometry not found."
        )

    return geometry


@router.delete("/{geometry_id}")
def delete_geometry(
    geometry_id: int,
    db: Session = Depends(get_db)
):
    deleted = GeometryService.delete_geometry(
        db,
        geometry_id
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Geometry not found."
        )

    return {
        "message": "Geometry deleted successfully."
    }
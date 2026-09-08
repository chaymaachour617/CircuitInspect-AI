from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.schemas.component import (
    ComponentCreate,
    ComponentUpdate,
    ComponentResponse,
)
from app.services.component_service import ComponentService

router = APIRouter(
    prefix="/components",
    tags=["Components"]
)


@router.post(
    "/",
    response_model=ComponentResponse,
    status_code=201
)
def create_component(
    component_data: ComponentCreate,
    db: Session = Depends(get_db)
):
    try:
        return ComponentService.create_component(
            db,
            component_data
        )

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


@router.get(
    "/",
    response_model=list[ComponentResponse]
)
def get_all_components(
    db: Session = Depends(get_db)
):
    return ComponentService.get_all_components(db)


@router.get(
    "/{component_id}",
    response_model=ComponentResponse
)
def get_component(
    component_id: int,
    db: Session = Depends(get_db)
):
    component = ComponentService.get_component(
        db,
        component_id
    )

    if component is None:
        raise HTTPException(
            status_code=404,
            detail="Component not found."
        )

    return component


@router.put(
    "/{component_id}",
    response_model=ComponentResponse
)
def update_component(
    component_id: int,
    component_data: ComponentUpdate,
    db: Session = Depends(get_db)
):
    component = ComponentService.update_component(
        db,
        component_id,
        component_data
    )

    if component is None:
        raise HTTPException(
            status_code=404,
            detail="Component not found."
        )

    return component


@router.delete("/{component_id}")
def delete_component(
    component_id: int,
    db: Session = Depends(get_db)
):
    deleted = ComponentService.delete_component(
        db,
        component_id
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Component not found."
        )

    return {
        "message": "Component deleted successfully."
    }
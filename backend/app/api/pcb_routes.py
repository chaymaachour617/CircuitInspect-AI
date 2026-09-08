from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.schemas.pcb import (
    PCBCreate,
    PCBUpdate,
    PCBResponse,
)
from app.services.pcb_service import PCBService

router = APIRouter(
    prefix="/pcbs",
    tags=["PCBs"]
)


@router.post(
    "/",
    response_model=PCBResponse,
    status_code=201
)
def create_pcb(
    pcb: PCBCreate,
    db: Session = Depends(get_db)
):
    try:
        return PCBService.create_pcb(db, pcb)
    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


@router.get(
    "/",
    response_model=list[PCBResponse]
)
def get_all_pcbs(
    db: Session = Depends(get_db)
):
    return PCBService.get_all_pcbs(db)


@router.get(
    "/{pcb_id}",
    response_model=PCBResponse
)
def get_pcb(
    pcb_id: int,
    db: Session = Depends(get_db)
):
    pcb = PCBService.get_pcb(db, pcb_id)

    if pcb is None:
        raise HTTPException(
            status_code=404,
            detail="PCB not found."
        )

    return pcb


@router.put(
    "/{pcb_id}",
    response_model=PCBResponse
)
def update_pcb(
    pcb_id: int,
    pcb: PCBUpdate,
    db: Session = Depends(get_db)
):
    updated_pcb = PCBService.update_pcb(
        db,
        pcb_id,
        pcb
    )

    if updated_pcb is None:
        raise HTTPException(
            status_code=404,
            detail="PCB not found."
        )

    return updated_pcb


@router.delete(
    "/{pcb_id}"
)
def delete_pcb(
    pcb_id: int,
    db: Session = Depends(get_db)
):
    deleted = PCBService.delete_pcb(
        db,
        pcb_id
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="PCB not found."
        )

    return {
        "message": "PCB deleted successfully."
    }
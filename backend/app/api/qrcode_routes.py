from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.schemas.qrcode import (
    QRCodeCreate,
    QRCodeUpdate,
    QRCodeResponse,
)
from app.services.qrcode_service import QRCodeService

router = APIRouter(
    prefix="/qrcodes",
    tags=["QR Codes"]
)


@router.post(
    "/",
    response_model=QRCodeResponse,
    status_code=201
)
def create_qrcode(
    qr_data: QRCodeCreate,
    db: Session = Depends(get_db)
):
    try:
        return QRCodeService.create_qrcode(db, qr_data)
    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


@router.get(
    "/",
    response_model=list[QRCodeResponse]
)
def get_all_qrcodes(
    db: Session = Depends(get_db)
):
    return QRCodeService.get_all_qrcodes(db)


@router.get(
    "/{qr_id}",
    response_model=QRCodeResponse
)
def get_qrcode(
    qr_id: int,
    db: Session = Depends(get_db)
):
    qr_code = QRCodeService.get_qrcode(db, qr_id)

    if qr_code is None:
        raise HTTPException(
            status_code=404,
            detail="QR Code not found."
        )

    return qr_code


@router.put(
    "/{qr_id}",
    response_model=QRCodeResponse
)
def update_qrcode(
    qr_id: int,
    qr_data: QRCodeUpdate,
    db: Session = Depends(get_db)
):
    qr_code = QRCodeService.update_qrcode(
        db,
        qr_id,
        qr_data
    )

    if qr_code is None:
        raise HTTPException(
            status_code=404,
            detail="QR Code not found."
        )

    return qr_code


@router.delete(
    "/{qr_id}"
)
def delete_qrcode(
    qr_id: int,
    db: Session = Depends(get_db)
):
    deleted = QRCodeService.delete_qrcode(
        db,
        qr_id
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="QR Code not found."
        )

    return {
        "message": "QR Code deleted successfully."
    }
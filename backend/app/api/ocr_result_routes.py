from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.schemas.ocr_result import (
    OCRResultCreate,
    OCRResultUpdate,
    OCRResultResponse,
)
from app.services.ocr_result_service import OCRResultService

router = APIRouter(
    prefix="/ocr-results",
    tags=["OCR Results"]
)


@router.post(
    "/",
    response_model=OCRResultResponse,
    status_code=201
)
def create_ocr_result(
    ocr_result_data: OCRResultCreate,
    db: Session = Depends(get_db)
):
    try:
        return OCRResultService.create_ocr_result(
            db,
            ocr_result_data
        )

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


@router.get(
    "/",
    response_model=list[OCRResultResponse]
)
def get_all_ocr_results(
    db: Session = Depends(get_db)
):
    return OCRResultService.get_all_ocr_results(db)


@router.get(
    "/{ocr_result_id}",
    response_model=OCRResultResponse
)
def get_ocr_result(
    ocr_result_id: int,
    db: Session = Depends(get_db)
):
    ocr_result = OCRResultService.get_ocr_result(
        db,
        ocr_result_id
    )

    if ocr_result is None:
        raise HTTPException(
            status_code=404,
            detail="OCR result not found."
        )

    return ocr_result


@router.get(
    "/inspection/{inspection_id}",
    response_model=list[OCRResultResponse]
)
def get_ocr_results_by_inspection(
    inspection_id: int,
    db: Session = Depends(get_db)
):
    return OCRResultService.get_ocr_results_by_inspection(
        db,
        inspection_id
    )


@router.put(
    "/{ocr_result_id}",
    response_model=OCRResultResponse
)
def update_ocr_result(
    ocr_result_id: int,
    ocr_result_data: OCRResultUpdate,
    db: Session = Depends(get_db)
):
    ocr_result = OCRResultService.update_ocr_result(
        db,
        ocr_result_id,
        ocr_result_data
    )

    if ocr_result is None:
        raise HTTPException(
            status_code=404,
            detail="OCR result not found."
        )

    return ocr_result


@router.delete("/{ocr_result_id}")
def delete_ocr_result(
    ocr_result_id: int,
    db: Session = Depends(get_db)
):
    deleted = OCRResultService.delete_ocr_result(
        db,
        ocr_result_id
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="OCR result not found."
        )

    return {
        "message": "OCR result deleted successfully."
    }
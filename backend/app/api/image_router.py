from fastapi import (
    APIRouter,
    Depends,
    File,
    Form,
    HTTPException,
    UploadFile
)

from sqlalchemy.orm import Session

from app.database.database import get_db

from app.repositories.image_repository import ImageRepository

from app.schemas.image_schema import (
    ImageCreate,
    ImageResponse,
    ImageType
)

from app.services.image_service import ImageService

router = APIRouter(
    prefix="/images",
    tags=["Images"]
)


# ==========================================================
# Upload Image
# ==========================================================

@router.post(
    "/upload",
    response_model=ImageResponse
)
def upload_image(
    image_type: ImageType = Form(...),
    image: UploadFile = File(...),
    db: Session = Depends(get_db)
):

    repository = ImageRepository(db)

    service = ImageService(repository)

    image_data = ImageCreate(
        image_type=image_type
    )

    try:

        return service.create_image(
            image_data=image_data,
            image_file=image
        )

    except ValueError as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


# ==========================================================
# Get All Images
# ==========================================================

@router.get(
    "/",
    response_model=list[ImageResponse]
)
def get_all_images(
    db: Session = Depends(get_db)
):

    repository = ImageRepository(db)

    service = ImageService(repository)

    return service.get_all_images()


# ==========================================================
# Get Image By ID
# ==========================================================

@router.get(
    "/{image_id}",
    response_model=ImageResponse
)
def get_image(
    image_id: int,
    db: Session = Depends(get_db)
):

    repository = ImageRepository(db)

    service = ImageService(repository)

    try:

        return service.get_image_by_id(
            image_id
        )

    except ValueError as e:

        raise HTTPException(
            status_code=404,
            detail=str(e)
        )


# ==========================================================
# Delete Image
# ==========================================================

@router.delete(
    "/{image_id}"
)
def delete_image(
    image_id: int,
    db: Session = Depends(get_db)
):

    repository = ImageRepository(db)

    service = ImageService(repository)

    try:

        service.delete_image(image_id)

        return {
            "message": "Image deleted successfully."
        }

    except ValueError as e:

        raise HTTPException(
            status_code=404,
            detail=str(e)
        )
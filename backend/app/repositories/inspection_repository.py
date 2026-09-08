from sqlalchemy.orm import Session

from app.models.inspection import Inspection
from app.schemas.inspection import (
    InspectionCreate,
    InspectionUpdate
)


class InspectionRepository:

    @staticmethod
    def create(db: Session, inspection_data: InspectionCreate):

        inspection = Inspection(
            **inspection_data.model_dump()
        )

        db.add(inspection)
        db.commit()
        db.refresh(inspection)

        return inspection

    @staticmethod
    def get_by_id(
        db: Session,
        inspection_id: int
    ):

        return (
            db.query(Inspection)
            .filter(
                Inspection.id == inspection_id
            )
            .first()
        )

    @staticmethod
    def get_all(db: Session):

        return db.query(Inspection).all()

    @staticmethod
    def get_by_pcb(
        db: Session,
        pcb_id: int
    ):

        return (
            db.query(Inspection)
            .filter(
                Inspection.pcb_id == pcb_id
            )
            .all()
        )

    @staticmethod
    def update(
        db: Session,
        inspection_id: int,
        inspection_data: InspectionUpdate
    ):

        inspection = (
            db.query(Inspection)
            .filter(
                Inspection.id == inspection_id
            )
            .first()
        )

        if inspection is None:
            return None

        update_data = inspection_data.model_dump(
            exclude_unset=True
        )

        for key, value in update_data.items():
            setattr(inspection, key, value)

        db.commit()
        db.refresh(inspection)

        return inspection

    @staticmethod
    def delete(
        db: Session,
        inspection_id: int
    ):

        inspection = (
            db.query(Inspection)
            .filter(
                Inspection.id == inspection_id
            )
            .first()
        )

        if inspection is None:
            return False

        db.delete(inspection)
        db.commit()

        return True
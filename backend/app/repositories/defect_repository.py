from sqlalchemy.orm import Session

from app.models.defect import Defect
from app.schemas.defect import (
    DefectCreate,
    DefectUpdate,
)


class DefectRepository:

    @staticmethod
    def create(
        db: Session,
        defect_data: DefectCreate
    ):
        defect = Defect(
            **defect_data.model_dump()
        )

        db.add(defect)
        db.commit()
        db.refresh(defect)

        return defect

    @staticmethod
    def get_by_id(
        db: Session,
        defect_id: int
    ):
        return (
            db.query(Defect)
            .filter(
                Defect.id == defect_id
            )
            .first()
        )

    @staticmethod
    def get_all(
        db: Session
    ):
        return db.query(Defect).all()

    @staticmethod
    def get_by_inspection(
        db: Session,
        inspection_id: int
    ):
        return (
            db.query(Defect)
            .filter(
                Defect.inspection_id == inspection_id
            )
            .all()
        )

    @staticmethod
    def get_by_component(
        db: Session,
        component_id: int
    ):
        return (
            db.query(Defect)
            .filter(
                Defect.component_id == component_id
            )
            .all()
        )

    @staticmethod
    def update(
        db: Session,
        defect_id: int,
        defect_data: DefectUpdate
    ):
        defect = (
            db.query(Defect)
            .filter(
                Defect.id == defect_id
            )
            .first()
        )

        if defect is None:
            return None

        update_data = defect_data.model_dump(
            exclude_unset=True
        )

        for key, value in update_data.items():
            setattr(defect, key, value)

        db.commit()
        db.refresh(defect)

        return defect

    @staticmethod
    def delete(
        db: Session,
        defect_id: int
    ):
        defect = (
            db.query(Defect)
            .filter(
                Defect.id == defect_id
            )
            .first()
        )

        if defect is None:
            return False

        db.delete(defect)
        db.commit()

        return True
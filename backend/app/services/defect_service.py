from sqlalchemy.orm import Session

from app.repositories.defect_repository import DefectRepository
from app.repositories.inspection_repository import InspectionRepository
from app.repositories.component_repository import ComponentRepository
from app.schemas.defect import (
    DefectCreate,
    DefectUpdate,
)


class DefectService:

    @staticmethod
    def create_defect(
        db: Session,
        defect_data: DefectCreate
    ):
        # Vérifier que l'inspection existe
        inspection = InspectionRepository.get_by_id(
            db,
            defect_data.inspection_id
        )

        if inspection is None:
            raise ValueError("Inspection not found.")

        # Vérifier le composant uniquement s'il est renseigné
        if defect_data.component_id is not None:

            component = ComponentRepository.get_by_id(
                db,
                defect_data.component_id
            )

            if component is None:
                raise ValueError("Component not found.")

        return DefectRepository.create(
            db,
            defect_data
        )

    @staticmethod
    def get_defect(
        db: Session,
        defect_id: int
    ):
        return DefectRepository.get_by_id(
            db,
            defect_id
        )

    @staticmethod
    def get_all_defects(
        db: Session
    ):
        return DefectRepository.get_all(db)

    @staticmethod
    def get_defects_by_inspection(
        db: Session,
        inspection_id: int
    ):
        return DefectRepository.get_by_inspection(
            db,
            inspection_id
        )

    @staticmethod
    def get_defects_by_component(
        db: Session,
        component_id: int
    ):
        return DefectRepository.get_by_component(
            db,
            component_id
        )

    @staticmethod
    def update_defect(
        db: Session,
        defect_id: int,
        defect_data: DefectUpdate
    ):
        return DefectRepository.update(
            db,
            defect_id,
            defect_data
        )

    @staticmethod
    def delete_defect(
        db: Session,
        defect_id: int
    ):
        return DefectRepository.delete(
            db,
            defect_id
        )
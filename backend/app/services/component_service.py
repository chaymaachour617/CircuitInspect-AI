from sqlalchemy.orm import Session

from app.repositories.component_repository import ComponentRepository
from app.repositories.geometry_repository import GeometryRepository
from app.schemas.component import ComponentCreate, ComponentUpdate


class ComponentService:

    @staticmethod
    def create_component(
        db: Session,
        component_data: ComponentCreate
    ):

        geometry = GeometryRepository.get_by_id(
            db,
            component_data.geometry_id
        )

        if geometry is None:
            raise ValueError("Geometry not found.")

        existing = ComponentRepository.get_by_geometry(
            db,
            component_data.geometry_id
        )

        if existing:
            raise ValueError(
                "This geometry already has a component."
            )

        return ComponentRepository.create(
            db,
            component_data
        )

    @staticmethod
    def get_component(
        db: Session,
        component_id: int
    ):
        return ComponentRepository.get_by_id(
            db,
            component_id
        )

    @staticmethod
    def get_all_components(db: Session):
        return ComponentRepository.get_all(db)

    @staticmethod
    def update_component(
        db: Session,
        component_id: int,
        component_data: ComponentUpdate
    ):
        return ComponentRepository.update(
            db,
            component_id,
            component_data
        )

    @staticmethod
    def delete_component(
        db: Session,
        component_id: int
    ):
        return ComponentRepository.delete(
            db,
            component_id
        )
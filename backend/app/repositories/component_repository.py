from sqlalchemy.orm import Session

from app.models.component import Component
from app.schemas.component import ComponentCreate, ComponentUpdate


class ComponentRepository:

    @staticmethod
    def create(db: Session, component_data: ComponentCreate):
        component = Component(**component_data.model_dump())

        db.add(component)
        db.commit()
        db.refresh(component)

        return component

    @staticmethod
    def get_by_id(db: Session, component_id: int):
        return (
            db.query(Component)
            .filter(Component.id == component_id)
            .first()
        )

    @staticmethod
    def get_by_geometry(db: Session, geometry_id: int):
        return (
            db.query(Component)
            .filter(Component.geometry_id == geometry_id)
            .first()
        )

    @staticmethod
    def get_all(db: Session):
        return db.query(Component).all()

    @staticmethod
    def update(
        db: Session,
        component_id: int,
        component_data: ComponentUpdate
    ):
        component = (
            db.query(Component)
            .filter(Component.id == component_id)
            .first()
        )

        if component is None:
            return None

        update_data = component_data.model_dump(exclude_unset=True)

        for key, value in update_data.items():
            setattr(component, key, value)

        db.commit()
        db.refresh(component)

        return component

    @staticmethod
    def delete(db: Session, component_id: int):

        component = (
            db.query(Component)
            .filter(Component.id == component_id)
            .first()
        )

        if component is None:
            return False

        db.delete(component)
        db.commit()

        return True
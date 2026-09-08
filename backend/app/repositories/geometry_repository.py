from sqlalchemy.orm import Session

from app.models.geometry import Geometry
from app.schemas.geometry import GeometryCreate, GeometryUpdate


class GeometryRepository:

    @staticmethod
    def create(db: Session, geometry_data: GeometryCreate):

        geometry = Geometry(**geometry_data.model_dump())

        db.add(geometry)
        db.commit()
        db.refresh(geometry)

        return geometry

    @staticmethod
    def get_by_id(db: Session, geometry_id: int):

        return db.query(Geometry).filter(
            Geometry.id == geometry_id
        ).first()

    @staticmethod
    def get_by_pcb(db: Session, pcb_id: int):

        return db.query(Geometry).filter(
            Geometry.pcb_id == pcb_id
        ).all()

    @staticmethod
    def get_all(db: Session):

        return db.query(Geometry).all()

    @staticmethod
    def update(
        db: Session,
        geometry_id: int,
        geometry_data: GeometryUpdate
    ):

        geometry = db.query(Geometry).filter(
            Geometry.id == geometry_id
        ).first()

        if geometry is None:
            return None

        update_data = geometry_data.model_dump(exclude_unset=True)

        for key, value in update_data.items():
            setattr(geometry, key, value)

        db.commit()
        db.refresh(geometry)

        return geometry

    @staticmethod
    def delete(db: Session, geometry_id: int):

        geometry = db.query(Geometry).filter(
            Geometry.id == geometry_id
        ).first()

        if geometry is None:
            return False

        db.delete(geometry)
        db.commit()

        return True
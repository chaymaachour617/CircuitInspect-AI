from sqlalchemy.orm import Session

from app.repositories.geometry_repository import GeometryRepository
from app.repositories.pcb_repository import PCBRepository
from app.schemas.geometry import GeometryCreate, GeometryUpdate


class GeometryService:

    @staticmethod
    def create_geometry(
        db: Session,
        geometry_data: GeometryCreate
    ):

        pcb = PCBRepository.get_by_id(
            db,
            geometry_data.pcb_id
        )

        if pcb is None:
            raise ValueError("PCB not found.")

        return GeometryRepository.create(
            db,
            geometry_data
        )

    @staticmethod
    def get_geometry(db: Session, geometry_id: int):

        return GeometryRepository.get_by_id(
            db,
            geometry_id
        )

    @staticmethod
    def get_all_geometries(db: Session):

        return GeometryRepository.get_all(db)

    @staticmethod
    def update_geometry(
        db: Session,
        geometry_id: int,
        geometry_data: GeometryUpdate
    ):

        return GeometryRepository.update(
            db,
            geometry_id,
            geometry_data
        )

    @staticmethod
    def delete_geometry(
        db: Session,
        geometry_id: int
    ):

        return GeometryRepository.delete(
            db,
            geometry_id
        )
from Core.Contracts.IRepository import IRepository
from Infrastructure.Database import db_connection
from typing import TypeVar, Generic

TEntity = TypeVar("TEntity")

class Repository(IRepository[TEntity], Generic[TEntity]):
    def __init__(self, session, entity_type:type[TEntity]):
        self.session = session
        self.entity_type = entity_type

    def find(self, id):
        pass

    def get_all(self):
        return [
            {
                column.name: getattr(entity, column.name)
                for column in self.entity_type.__table__.columns
            }
            for entity in self.session.query(self.entity_type).all()
        ]

    def add(self, entity:TEntity):
        self.session.add(entity)


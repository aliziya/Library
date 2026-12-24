from typing import TypeVar, Generic
from abc import ABC, abstractmethod

TEntity = TypeVar("TEntity")

class IRepository(ABC, Generic[TEntity]):
    
    @abstractmethod
    def find(self, id):
        pass

    @abstractmethod
    def get_all(self):
        pass

    @abstractmethod
    def add(self, entity:TEntity):
        pass

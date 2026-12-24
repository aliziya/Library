from typing import TypeVar, Generic
from abc import ABC, abstractmethod
from Models.book_search_dto import BookSearchDto

class IBookRepository(ABC):

    @abstractmethod
    def Search(filter: BookSearchDto):
        pass

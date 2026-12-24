from Infrastructure.Repositories.repository import Repository
from Infrastructure.Database.db_connection import DbConnection
from Core.Models.book_addition_dto import BookAdditionDto
from datetime import datetime

class BookService:

    def __init__(self, repository):
        self.repository = repository

    def add(self, model: BookAdditionDto):
        try:
            book = self.db.Book(
                Title = model.Title,
                Author = model.Author,
                PublishDate = model.PublishDate,
                Publisher = model.Publisher,
                Price = model.Price,
                InsertDate = datetime.now()
            )

            self.repository.add(book)
        except Exception as ex:
            print(ex)

    def search_books(self):
        return self.repository.get_all()
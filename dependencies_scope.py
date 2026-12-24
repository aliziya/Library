from Infrastructure.Database import db_connection
from Core.Services.book_service import BookService
from Infrastructure.Repositories.repository import Repository

class DependenciesScope:
    def __init__(self, db):
        session = db.SessionFactory()
        self.bookRepository = Repository(session, db.Book)
        self.bookService = BookService(self.bookRepository, db.Book)

    def 
        
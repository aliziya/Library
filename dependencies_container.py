from Infrastructure.Database.db_connection import DbConnection
from Core.Services.book_service import BookService

class DependenciesContainer:

    def __init__(self):
        self.db = DbConnection()

    def CreateEngine(self):
        if(self.engine == None):
            self.engine = self.db.CreateEngine()
        
    def add_services(self):
        self.CreateEngine()
        self.bookService = BookService(self.db.sessionFactory(), self.db)
        
from Infrastructure.Database.db_connection import DbConnection
from Core.Services.book_service import BookService

class DependenciesContainer:

    def __init__(self):
        self.db = DbConnection()
        engine = self.db.CreateEngine()

    def add_services(self):
        self.CreateEngine()
        self.bookService = BookService(self.db.sessionFactory(), self.db)
        

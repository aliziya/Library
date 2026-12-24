from sqlalchemy import create_engine, MetaData
from sqlalchemy.ext.automap import automap_base
from sqlalchemy.orm import sessionmaker

class DbConnection:

    def __init__(self):
        self.engine = None
        self.sessionFactory = None
        self.Book = None
        self.Customer = None
        self.Borrow = None

    def CreateEngine(self):
        self.engine = create_engine(
            "sqlite:///Infrastructure/Database/Library.db",
            echo=False
        )

        metadata = MetaData()
        metadata.reflect(bind=self.engine)

        Base = automap_base(metadata=metadata)
        Base.prepare()

        self.sessionFactory = sessionmaker(bind=self.engine)
        self.Book = Base.classes.Book
        self.Customer = Base.classes.Customer
        self.Borrow = Base.classes.BorrowBook

        return self.engine
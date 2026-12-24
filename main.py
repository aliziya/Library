from Infrastructure.Database.db_connection import DbConnection
from Core.Services.book_service import BookService
from Core.Models.book_addition_dto import BookAdditionDto
import json

db = DbConnection() 
db.CreateEngine()

session = db.sessionFactory()

service = BookService(session, db)
# model = BookAdditionDto(
#     Title = "javanan chera",
#     Author = "Ali Ziya Gargari",
#     PublishDate = "2025-02-12",
#     Publisher = "Entesharati testi",
#     Price = 3450000
# )

# result = service.add(model)
books = service.search_books()
result = json.dumps(books, default=str, ensure_ascii=False, indent=4)
print(result)
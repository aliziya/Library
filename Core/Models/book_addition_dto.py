from datetime import datetime 
from dataclasses import dataclass

@dataclass
class BookAdditionDto:
    Title: str
    Author: str
    PublishDate: datetime
    Publisher: str
    Price: float
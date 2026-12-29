from beanie import Document, Link
from typing import Optional
from app.models.user import User

class Item(Document):
    name: str
    description: Optional[str] = None
    price: float
    owner: Link[User]       # reference to User
    in_stock: bool = True

    class Settings:
        name = "items"
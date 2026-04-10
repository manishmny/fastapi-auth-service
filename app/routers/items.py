from fastapi import APIRouter, HTTPException
from typing import List
from app.models.item import Item

router = APIRouter()
db: List[Item] = []   # in-memory store (replace with real DB)

@router.get("/", response_model=List[Item])
def list_items():
    return db

@router.post("/", response_model=Item, status_code=201)
def create_item(item: Item):
    db.append(item)
    return item

@router.get("/{item_id}", response_model=Item)
def get_item(item_id: int):
    for item in db:
        if item.id == item_id:
            return item
    raise HTTPException(status_code=404, detail="Item not found")

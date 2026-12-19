from typing import List

from fastapi import APIRouter, HTTPException, status

from app.database import get_collection, next_id
from app.schemas import CategoryCreate, CategoryOut

router = APIRouter(prefix="/categories", tags=["Categories"])


@router.get("", response_model=List[CategoryOut])
def list_categories():
    cats = list(get_collection("categories").find({}, {"_id": 0}).sort("name", 1))
    return [CategoryOut(**c) for c in cats]


@router.post("", response_model=CategoryOut, status_code=status.HTTP_201_CREATED)
def create_category(payload: CategoryCreate):
    cats = get_collection("categories")
    if cats.find_one({"name": payload.name.strip()}, {"_id": 0}):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Category already exists.")
    doc = {"id": next_id("categories"), "name": payload.name.strip(), "description": payload.description}
    cats.insert_one(doc)
    return CategoryOut(**doc)

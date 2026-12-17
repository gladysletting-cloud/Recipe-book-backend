from pydantic import BaseModel, Field


class CategoryCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    description: str = ""


class CategoryOut(BaseModel):
    id: int
    name: str
    description: str

    model_config = {"from_attributes": True}

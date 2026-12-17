from sqlalchemy import Column, Float, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship

from app.database import Base
from app.models.user import user_favorites


class Recipe(Base):
    __tablename__ = "recipes"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), index=True, nullable=False)
    description = Column(Text, default="", nullable=False)
    category = Column(String(100), index=True, default="General", nullable=False)
    servings = Column(Integer, default=2, nullable=False)
    status = Column(String(20), default="pending", nullable=False)
    steps_json = Column(Text, default="[]", nullable=False)

    ingredients = relationship("RecipeIngredient", back_populates="recipe", cascade="all, delete-orphan")
    favorited_by = relationship("User", secondary=user_favorites, back_populates="favorites")


class RecipeIngredient(Base):
    __tablename__ = "recipe_ingredients"

    id = Column(Integer, primary_key=True, index=True)
    recipe_id = Column(Integer, ForeignKey("recipes.id", ondelete="CASCADE"), nullable=False)
    name = Column(String(120), index=True, nullable=False)
    quantity = Column(Float, default=1.0, nullable=False)
    unit = Column(String(50), default="", nullable=False)

    recipe = relationship("Recipe", back_populates="ingredients")

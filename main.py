from fastapi import FastAPI

app = FastAPI()

recipes = [
    {
        "id": 1,
        "title": "Pilau",
        "category": "Dinner",
        "cooking_time": 60,
        "servings": 4,
        "ingredients": ["rice", "beef", "onions", "pilau masala"],
        "steps": ["Fry the onions", "Add the beef and spices", "Add rice and water, then simmer"],
    },
    {
        "id": 2,
        "title": "Mandazi",
        "category": "Snacks",
        "cooking_time": 40,
        "servings": 6,
        "ingredients": ["flour", "sugar", "milk", "cardamom"],
        "steps": ["Mix the dough", "Let it rest", "Cut and deep fry until golden"],
    },
]


@app.get("/")
def home():
    return {"message": "Welcome to the Recipe Book API"}


@app.get("/recipes")
def get_recipes():
    return recipes
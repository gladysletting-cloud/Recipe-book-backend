from fastapi import FastAPI

app = FastAPI(
    title = "Recipe Book API",
    description = "Backend for the Recipe Book System.",
    version = "0.1.0",
)

@app.get("/", tags=["Root"])
def home():
    return {"message": "Welcome to the Recipe Book API"}
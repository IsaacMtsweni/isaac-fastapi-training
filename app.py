from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello Isaac"}

@app.get("/about")
def about():
    return {
        "name": "Isaac Mtsweni",
        "role": "AI Graduate",
        "company": "Takealot"
    }
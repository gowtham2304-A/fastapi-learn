from fastapi import FastAPI
from datetime import datetime

app = FastAPI(title="Gowtham's First API")

@app.get("/")
def home():
    return {
        "message": "Welcome to my first API!",
        "creator": "Gowtham Manthripragada",
        "date": datetime.now().strftime("%Y-%m-%d"),
        "status": "🚀 Learning FastAPI"
    }

@app.get("/greet/{name}")
def greet(name: str):
    return {
        "greeting": f"Hello {name}!",
        "message": "Welcome to my API!"
    }

@app.get("/add")
def add(a: int, b: int):
    return {
        "number1": a,
        "number2": b,
        "sum": a + b
    }

@app.get("/multiply")
def multiply(a: int, b: int):
    return {
        "number1": a,
        "number2": b,
        "product": a * b
    }

@app.get("/about")
def about():
    return {
        "name": "Gowtham Manthripragada",
        "university": "Chandigarh University",
        "year": "2nd Year (4th Semester)",
        "goal": "Become ML Engineer",
        "skills": ["Python", "SQL", "Power BI", "FastAPI (learning)"]
    }
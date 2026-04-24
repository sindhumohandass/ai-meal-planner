from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "AI Meal Planner Running"}

@app.get("/meal")
def meal(goal: str):
    goal = goal.lower()

    if "fat" in goal:
        plan = "Breakfast: Oats\nLunch: Rice + Dal\nDinner: Salad + Chicken"

    elif "muscle" in goal:
        plan = "Breakfast: Eggs + Milk\nLunch: Chicken + Rice\nDinner: Paneer + Roti"

    else:
        plan = "Balanced diet recommended"

    return {"plan": plan}
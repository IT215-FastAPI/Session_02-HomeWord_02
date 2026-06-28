from fastapi import FastAPI
from typing import List, Dict

app = FastAPI()

students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"},
]


@app.get("/students", response_model=List[Dict])
def get_students() -> List[Dict]:
    return students
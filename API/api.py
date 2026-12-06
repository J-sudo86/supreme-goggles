from fastapi import FastAPI
from pydantic import BaseModel

my_api = FastAPI()

class Student(BaseModel):
    name: str
    interests: list

what: str  = 9
careers = {"finance": ["money", "econs"], "lawyer": ["debate"], "doctor":["science", "bio", "service"]}


@my_api.post("/recommend")
def career_recommend(student: Student):
    career = ""
    for interests in careers.items():
        for interest in student.interests:
            if interest in interests[1]:
                career = interests[0]
    return {"name":student.name, "interests":student.interests, "career":career}

import uvicorn
uvicorn.run(my_api, host="0.0.0.0", port=8001)

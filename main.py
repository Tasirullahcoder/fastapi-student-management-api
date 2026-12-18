from fastapi import FastAPI,HTTPException,Path
app=FastAPI()
import json


@app.get("/users/{user_Id}") # this is our path parameter
async def get_user(user_Id: int):
    return {
        "user_id": user_Id,
        "message": "User found successfully through path parameter"
    }

@app.get("/product") # this is our QUERRY parameter
async def get_products(catogary: str):
    return {
        "catogary": catogary,
        "message": "Products fetched successfully through Quarry parameter"
    }
# below is helper function
def Load_data():
    with open("students.json","r")as file:
        return json.load(file)

@app.get("/student") #get all student DATA
async def student():
    return Load_data()


@app.get('/get_user/{student_Id}') # get one student detail and also this is our path parameter
async def get_one_user(student_Id:str=Path(...,description="the student id",examples=["S001"])):
    data=Load_data()
    if student_Id not in data:
        raise HTTPException(
            status_code=404,
            detail=f"STUDENT DOES NOT FOUND AT {student_Id} ID"
        )
    else: 
        return data[student_Id]
from fastapi import FastAPI
import json


app = FastAPI()

def load_data():
    with open('patients.json', 'r') as f :
        data = json.load(f)
    return data

@app.get("/")
def hello():
    return {'message':'Patient Management System API'}

@app.get('/about')
def about():
    return {"message: A fully functional API to manage your patient record"}
@app.get("/view")
def veiw():
    data = load_data()
    return data 

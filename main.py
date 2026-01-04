from fastapi import FastAPI
import json

app = FastAPI()

@app.get('/')
def about():
    return{"message":"Hello my s akbar ali "}

@app.get('/services')
def services():
    return{"message":"This is services page "}

@app.get('/contact')
def contact():
    return{"message":"This is contact page"}                    

def load_json_data():
    with open('patients.json', 'r') as file:
        data = json.load(file)
    return data

@app.get('/patients')
def patients():
    data = load_json_data()
    return data  

@app.get('/patients/{patient_id}')
def get_patient(patient_id: str):
    data = load_json_data()
    if patient_id in data:
        return data[patient_id]
    
    


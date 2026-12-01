from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel
import pickle

final_model = pickle.load(open('spam_model.pkl', 'rb'))
vectorizer = pickle.load(open('vectorizer.pkl', 'rb'))

class SMSData(BaseModel):
    message:str

app = FastAPI()

@app.get('/')
def hello():
    return FileResponse("../frontend/index.html")

@app.post('/detect')
def detect(obj1: SMSData):
    q = [obj1.message]
    q_tfidf = vectorizer.transform(q)
    yp = final_model.predict(q_tfidf)[0]
    probability = final_model.predict_proba(q_tfidf)[0]
    confidence = probability[1] if yp == 'spam' else probability[0]
    return {
        'Prediction': yp,
        'Confidence': round(float(confidence) * 100, 2)
    }
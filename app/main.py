from pathlib import Path
import joblib, numpy as np
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from app.schemas import HouseFeatures
app=FastAPI(title='California House Price API')
model=joblib.load('model/house_price_model.joblib')
app.mount('/static',StaticFiles(directory='app/static'),name='static')
@app.get('/',response_class=HTMLResponse)
def home(): return Path('app/static/index.html').read_text()
@app.get('/health')
def health(): return {'status':'healthy'}
@app.post('/predict')
def predict(features:HouseFeatures):
 x=[[features.MedInc,features.HouseAge,features.AveRooms,features.AveBedrms,features.Population,features.AveOccup,features.Latitude,features.Longitude]]
 return {'predicted_price':round(float(model.predict(np.array(x))[0])*100000,2)}

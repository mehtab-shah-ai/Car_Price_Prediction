from fastapi import FastAPI
from fastapi.responses import JSONResponse
import joblib
import pandas as pd
from schema.user_input import UserInput

app = FastAPI()
pipeline = joblib.load('model/car_price_model.joblib')

model_version="1.0.0"

@app.get('/')
def home():
    return {"message":"Car Price Prediction Api"}

@app.get('/health')
def health():
    return {
        'Status':'OK',
        'version':model_version,
        'model_loaded':pipeline is not None
    }

@app.post('/predict')
def prediction(input: UserInput):

    #1: .strip() → case/space issue solve
    user_df = pd.DataFrame([{
        'model'        : input.model.strip(),
        'year'         : input.year,
        'transmission' : input.transmission.strip(),
        'mileage'      : input.mileage,
        'fuelType'     : input.fuelType.strip(),
        'tax'          : input.tax,
        'mpg'          : input.mpg,
        'engineSize'   : input.engineSize
    }])


    predicted_price = float(pipeline.predict(user_df)[0])

    return JSONResponse(content={
        'predicted_price' : f'£{round(predicted_price, 2):,}',
        'model'           : input.model,
        'year'            : input.year,
    })
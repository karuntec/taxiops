import os,time
import mlflow.xgboost
import pandas as pd
from fastapi import FastAPI
from prometheus_client import Counter,Histogram,make_asgi_app
from pydantic import BaseModel, Field

from src.features import FEATURES

app=FastAPI(title="taxiops-api")
app.mount("/metrics",make_asgi_app())


MODEL=mlflow.xgboost.load_model(os.getenv("MODEL_PATH","model"))
REQS=Counter("predict_requests_total","prediction requests")
LAT=Histogram("predict_latency_seconds","prediction latency")
OUT=Histogram("predict_duration_minutes","predicted duration",buckets=[2,5,10,15,20,30,45,60,90,120])

class Trip(BaseModel):
    PULocationID:int
    DOLocationID:int
    trip_distance:float
    passenger_count:float=1
    hour:int=Field(ge=0,le=23)
    dayofweek:int

@app.get("/health")

def health():
    return {"status":"ok"}

@app.post("/predict")
def predict(trip:Trip):
    to=time.time()
    row=pd.DataFrame([trip.model_dump()])[FEATURES]
    minutes=float(MODEL.predict(row)[0])
    REQS.inc(); OUT.observe(minutes);LAT.observe(time.time()-to)
    return {"duration_minutes":round(minutes,2)}


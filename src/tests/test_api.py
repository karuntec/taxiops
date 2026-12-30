import importlib,os
import mlflow.xgboost
import numpy as np
import pandas as pd
import pytest
import xgboost as xgb
from fastapi.testclient import TestClient

from src.features import FEATURES

GOOD={"PULocationID":161,"DOLocationID":237,"trip_distance":2.4,"passenger_count":1,"hour":18,"dayofweek":4}

@pytest.fixture(scope="module")

def client(tmp_path_factory):
    path=tmp_path_factory.mktemp("m")/"model"
    X=pd.DataFrame(np.random.rand(200,len(FEATURES)),columns=FEATURES)
    y=np.random.rand(200)*30
    mlflow.xgboost.save_model(xgb.XGBRegressor(n_estimators=5).fit(X,y),str(path))
    os.environ["MODEL_PATH"]=str(path)
    return TestClient(importlib.import_module("src.api.main").app)

def test_health(client):
    assert client.get("/health").json()=={"status":"ok"}

def test_predict_returns_a_duration(client):
    r=client.post("/predict",json=GOOD)
    assert r.status_code==200
    assert "duration_minutes" in r.json()

def test_predict_rejects_bad_input(client):
    assert client.post("/predict",json={**GOOD,"hour":99}).status_code==422
    
                                        
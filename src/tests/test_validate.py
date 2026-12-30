import pandas as pd
import pytest
from src.validate import validate

def make(distance):
    t0=pd.Timestamp("2024-01-01 10:00")
    n=100
    return pd.DataFrame({
        "tpep_pickup_datetime":[t0]*n,
        "tpep_dropoff_datetime":[t0+pd.Timedelta(minutes=10)]*n,
        "PULocationID":[10]*n,
        "DOLocationID":[20]*n,
        "trip_distance":[distance]*n,
        "passenger_count":[1.0]*n,

    })

def test_accepts_good_data():
    validate(make(2.0))

def test_rejects_zero_distance():
    with pytest.raises(Exception):
        validate(make(-1.0))

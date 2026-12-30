import pandas as pd
from src.features import FEATURES,build_features

def test_filters_zero_minute_trips():
    t0=pd.Timestamp("2024-01-01 10:00")
    df=pd.DataFrame({
        "tpep_pickup_datetime":[t0,t0],
        "tpep_dropoff_datetime":[t0+pd.Timedelta(minutes=15),t0],
        "PULocationID":[1,2],
        "DOLocationID":[2,3],
        "trip_distance":[2.0,1.0],
        "passenger_count":[1.0,None],
    })
    X,y=build_features(df)
    assert len(X)==1
    assert list(X.columns)==FEATURES
    assert y.iloc[0]==15
    
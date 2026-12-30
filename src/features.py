import pandas as pd

FEATURES=["PULocationID", "DOLocationID", "trip_distance", "passenger_count","hour","dayofweek"]

def build_features(df:pd.DataFrame):
    df=df.copy()
    df["duration"]=(df.tpep_dropoff_datetime-df.tpep_pickup_datetime).dt.total_seconds()/60
    df=df[df.duration.between(1,120) & (df.trip_distance.between(0.1,100))]
    df["hour"]=df.tpep_pickup_datetime.dt.hour
    df["dayofweek"]=df.tpep_pickup_datetime.dt.dayofweek
    df["passenger_count"]=df.passenger_count.fillna(1)
    return df[FEATURES],df["duration"]

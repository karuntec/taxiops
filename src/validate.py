import sys ,pathlib
import pandas as pd
import pandera.pandas as pa

def mostly(fn,share=0.99):
    return pa.Check(lambda s:fn(s).mean()>=share,error=f"more than {1-share:.0%} of values fail the rule")

schema=pa.DataFrameSchema(
    {
        "tpep_pickup_datetime":pa.Column("datetime64[ns]",nullable=False),
        "tpep_dropoff_datetime":pa.Column("datetime64[ns]",nullable=False),
        "PULocationID":pa.Column(int, checks=[mostly(lambda s:s.between(1,265))]),
        "DOLocationID":pa.Column(int, checks=[mostly(lambda s:s.between(1,265))]),
        "trip_distance":pa.Column(float, checks=[mostly(lambda s:s.between(0.1,100))]),
        "passenger_count":pa.Column(float,nullable=True),
    },
    coerce=True,
)

def validate(df:pd.DataFrame)->None:
    schema.validate(df,lazy=True)
    bad_order=(df.tpep_dropoff_datetime<=df.tpep_pickup_datetime).mean()
    if bad_order>0.02:
        raise ValueError(f"{bad_order:.1%} of trips end before they start")

if __name__=="__main__":
    for p in sorted(pathlib.Path(sys.argv[1]).glob("*.parquet")):
        
        df=pd.read_parquet(p)
        validate(df)
        


                    
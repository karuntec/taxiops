import os,sys
import mlflow,mlflow.xgboost
import pandas as pd
import xgboost as xgb
from sklearn.metrics import mean_absolute_error,mean_squared_error
from sklearn.model_selection import train_test_split


from src.features import build_features

PARAMS=dict(n_estimators=300,max_depth=8,learning_rate=0.1,subsample=0.8,tree_method="hist",n_jobs=4,random_state=42)

def main(paths):
    mlflow.set_tracking_uri(os.getenv("MLFLOW_TRACKING_URI","sqlite:///mlflow.db"))
    mlflow.set_experiment("taxi-duration")

    df=pd.concat([pd.read_parquet(p) for p in paths],ignore_index=True)
    X,y=build_features(df)
    X_tr,X_val,y_tr,y_val=train_test_split(X,y,test_size=0.2,random_state=42)

    with mlflow.start_run():
        mlflow.log_params(PARAMS)
        mlflow.log_param("train_files",",".join(paths))
        mlflow.log_param("train_rows",len(X))

        model=xgb.XGBRegressor(**PARAMS).fit(X_tr,y_tr)
        pred=model.predict(X_val)
        rmse=mean_squared_error(y_val,pred)**0.5
        mae=mean_absolute_error(y_val,pred)
        mlflow.log_metric("rmse",rmse)
        mlflow.log_metric("mae",mae)

        X_tr.sample(min(2000,len(X_tr)),random_state=1).to_parquet("reference.parquet")
        mlflow.log_artifact("reference.parquet")
        mlflow.xgboost.log_model(model,"model",registered_model_name="taxi-duration")
        print(f"rows={len(X)} rmse={rmse:.2f} mae={mae:.2f}")

if __name__=="__main__":
    main(sys.argv[1:])
    
        
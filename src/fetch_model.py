import os,shutil,sys
import mlflow,mlflow.xgboost
from mlflow.tracking import MlflowClient

def main(use_latest:bool):
    mlflow.set_tracking_uri(os.getenv("MLFLOW_TRACKING_URI","sqlite:///mlflow.db"))
    versions=MlflowClient().search_model_versions("name='taxi-duration'")
    if not use_latest:
        versions=[v for v in versions if v.tags.get("stage")=="production"]
    if not versions:
        raise SystemExit("no matching model versions found")
    v=max(versions,key=lambda v:int(v.version))
    model=mlflow.xgboost.load_model(f"models:/taxi-duration/{v.version}")
    shutil.rmtree("model",ignore_errors=True)
    mlflow.xgboost.save_model(model,"model")
    print("exported model version",v.version,"to ./model")

if __name__=="__main__":
    main(use_latest="--latest" in sys.argv)
    

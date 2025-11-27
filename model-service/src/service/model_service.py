from settings import PATH_MODEL
from config.schema import Transaction
import pickle as pkl
import pandas as pd
import mlflow
import logging

logger = logging.getLogger(__name__)

_model = None

def load_model():
    global _model
    
    if _model is not None:
        logger.info("Using cached model")
        return _model
    
    logger.info("Loading model for the first time...")
    try: 
        mlflow.set_tracking_uri("http://mlflow:5000")
        _model = mlflow.pyfunc.load_model(
            model_uri="models:/xgboost/2"
        )
        logger.info("Model loaded from MLflow successfully")
    except Exception as e:
        logger.warning(f"MLflow load failed: {e}. Loading from pickle...")
        with open(PATH_MODEL, "rb") as f:
            _model = pkl.load(f)
        logger.info("Model loaded from pickle successfully")
    
    return _model

def predict(transaction: Transaction):
    model = load_model()
    input_data = pd.DataFrame([transaction.__dict__])
    prediction = model.predict(input_data)[0]
    return prediction
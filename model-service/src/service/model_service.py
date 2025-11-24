from settings import PATH_MODEL
from config.schema import Transaction
import pickle as pkl
import pandas as pd

def load_model():
    with open(PATH_MODEL, "rb") as f:
        model = pkl.load(f)
    return model

def predict(transaction: Transaction):
    model = load_model()
    input_data = pd.DataFrame([transaction.__dict__])
    prediction = model.predict(input_data)[0]
    return prediction
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, OrdinalEncoder, TargetEncoder

def create_preprocessor():
    ohe_cols = ['category']
    oe = ['gender']
    te = ['job', 'merchant']
    
    ohe_pipeline = Pipeline(steps=[
        ('onehot', OneHotEncoder(handle_unknown='ignore'))
    ])

    oe_pipeline = Pipeline(steps=[
        ('ordinal', OrdinalEncoder())
    ])

    te_pipeline = Pipeline(steps=[
        ('target', TargetEncoder())
    ])

    preprocessor = ColumnTransformer(transformers=[
        ('ohe', ohe_pipeline, ohe_cols),
        ('oe', oe_pipeline, oe),
        ('te', te_pipeline, te)
    ], remainder='passthrough') 

    return preprocessor
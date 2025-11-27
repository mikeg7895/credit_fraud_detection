import mlflow
import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
from imblearn.combine import SMOTEENN
from preprocessor import create_preprocessor

def train_model():
    print("Loading data...")
    path = "../data/processed/fraudTrain_processed.csv"
    df = pd.read_csv(path, index_col=0)

    preprocessor = create_preprocessor()
    X = df.drop(columns=['is_fraud'])
    y = df['is_fraud']

    print("Splitting data into train and test sets...")
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    print("Preprocessing data...")
    preprocess_data = Pipeline(steps=[('preprocessor', preprocessor)])
    preprocess_data.fit(X_train, y_train)
    X_train_processed = preprocess_data.transform(X_train)
    X_test_processed = preprocess_data.transform(X_test)

    print("Applying SMOTEENN to handle class imbalance...")
    smote_enn = SMOTEENN(random_state=42)
    X_resampled, y_resampled = smote_enn.fit_resample(X_train_processed, y_train)

    print("Training RandomForestClassifier...")
    params = {
        'n_estimators': 300,
        'min_samples_split': 2,
        'max_depth': 20,
        'class_weight': 'balanced',
        'random_state': 42
    }
    model = RandomForestClassifier(**params)
    model.fit(X_resampled, y_resampled)

    print("Evaluating model...")
    y_pred = model.predict(X_test_processed)
    report = classification_report(y_test, y_pred, output_dict=True)
    print("Classification Report:")
    print(classification_report(y_test, y_pred))
    precision = float(report['1']['precision'])
    recall = float(report['1']['recall'])
    f1 = float(report['1']['f1-score'])

    mlflow.log_params(params)
    mlflow.log_metric("precision", precision)
    mlflow.log_metric("recall", recall)
    mlflow.log_metric("f1_score", f1)

    print("Building final pipeline...")
    final_pipeline = Pipeline(steps=[
        ('preprocessor', preprocessor),
        ('model', model)
    ])

    mlflow.sklearn.log_model(final_pipeline, "credit_fraud_model")


if __name__ == "__main__":
    mlflow.set_tracking_uri("http://localhost:5000")
    mlflow.set_experiment("credit_fraud")
    with mlflow.start_run(run_name="random_forest_smoteenn"):
        train_model()
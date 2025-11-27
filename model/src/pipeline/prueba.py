import mlflow
import pandas as pd
from sklearn.dummy import DummyClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

def quick_test():
    print("=== QUICK MLflow TEST ===")

    # 1. ENVÍA TODO AL SERVIDOR MLflow EN DOCKER
    mlflow.set_tracking_uri("http://localhost:5000")
    mlflow.set_experiment("mlflow_quick_test2")
    print("Tracking URI:", mlflow.get_tracking_uri())
    print("Experiment:", mlflow.get_experiment_by_name("mlflow_quick_test"))
    # 2. CARGA SOLO 200 FILAS
    df = pd.read_csv("../data/processed/fraudTrain_processed.csv").head(200)
    X = df.drop(columns=["is_fraud"])
    y = df["is_fraud"]

    # 3. SPLIT RAPIDÍSIMO
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

    with mlflow.start_run(run_name="quick_dummy_run"):
        # 4. MODELO ultraliviano
        model = DummyClassifier(strategy="most_frequent")
        model.fit(X_train, y_train)

        # 5. METRICAZO rápido
        preds = model.predict(X_test)
        acc = accuracy_score(y_test, preds)

        mlflow.log_metric("accuracy", acc)
        mlflow.log_param("dummy_strategy", "most_frequent")

        # 6. GUARDA EL MODELO
        mlflow.sklearn.log_model(model, "dummy_model")

    print("✨ DONE! Check MLflow at: http://localhost:5000")

if __name__ == "__main__":
    quick_test()
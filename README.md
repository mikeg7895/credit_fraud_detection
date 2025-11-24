# Credit Card Fraud Detection System

A comprehensive end-to-end machine learning system for detecting fraudulent credit card transactions. This project implements a microservices architecture with a FastAPI backend, ML model service, Redis message queue, and interactive Jupyter notebooks for model development.

## 🏗️ Architecture

```
┌─────────────┐      ┌─────────────┐      ┌──────────────┐      ┌─────────────┐
│   Frontend  │─────▶│   Backend   │─────▶│    Redis     │─────▶│Model Service│
│  (Streamlit)│      │  (FastAPI)  │      │Message Queue │      │   (Python)  │
└─────────────┘      └─────────────┘      └──────────────┘      └─────────────┘
                           │                                             │
                           │                                             │
                           └────────────── Response ─────────────────────┘
```

### Components

- **Backend API**: FastAPI REST API for receiving prediction requests
- **Model Service**: Standalone Python service that processes predictions asynchronously
- **Redis**: Message broker for asynchronous communication between services
- **Frontend**: Streamlit web application for user interaction
- **Notebooks**: Jupyter notebooks for EDA, preprocessing, and model training

## 📊 Machine Learning Pipeline

### 1. Data Processing (`model/src/features/etl.py`)
Feature engineering includes:
- **Temporal features**: Hour, day of week, month, weekend indicator
- **Geographic features**: Distance between cardholder and merchant
- **Demographic features**: Age calculation from date of birth
- **Data cleaning**: Removal of PII and unnecessary columns

### 2. Preprocessing (`model/src/pipeline/preprocessor.py`)
- **OneHotEncoder**: Category encoding (shopping categories)
- **OrdinalEncoder**: Gender encoding
- **TargetEncoder**: High-cardinality features (job, merchant)
- **Passthrough**: Numerical features preserved

### 3. Class Imbalance Handling
- **SMOTEENN**: Combined oversampling and undersampling technique
- Addresses the highly imbalanced nature of fraud detection

### 4. Model Training
Multiple models evaluated:
- Logistic Regression
- Decision Trees
- Random Forest (best performer)
- K-Nearest Neighbors

Hyperparameter tuning with:
- RandomizedSearchCV for efficient parameter search
- F1-score optimization (balanced precision/recall for fraud detection)

## 🚀 Getting Started

### Prerequisites

- Docker & Docker Compose
- Python 3.11+ (for local development)
- Git

### Installation

1. **Clone the repository**
```bash
git clone <repository-url>
cd credit-fraud
```

2. **Build and start all services**
```bash
docker-compose up --build
```

This will start:
- Backend API on `http://localhost:8000`
- Redis on `localhost:6379`
- Model Service (background worker)

3. **Access the API documentation**
```bash
# Swagger UI
http://localhost:8000/docs

# ReDoc
http://localhost:8000/redoc
```

## 📁 Project Structure

```
credit-fraud/
├── backend/                    # FastAPI REST API
│   ├── src/
│   │   ├── core/              # Configuration and settings
│   │   ├── models/            # Pydantic request/response models
│   │   ├── routes/            # API endpoints
│   │   ├── services/          # Business logic
│   │   └── utils/             # Redis client and utilities
│   ├── Dockerfile
│   └── requirements.txt
│
├── model-service/             # ML Model Service
│   ├── src/
│   │   ├── config/           # Schema definitions and Redis config
│   │   ├── service/          # Model loading and prediction logic
│   │   ├── main.py           # Worker entry point
│   │   └── settings.py       # Service configuration
│   ├── artifacts/            # Trained models and pipelines
│   │   ├── final_model.pkl
│   │   ├── preprocessor_fitted.pkl
│   │   └── smote_enn.pkl
│   ├── Dockerfile
│   └── requirements.txt
│
├── model/                     # Model development code
│   └── src/
│       ├── features/         # ETL and feature engineering
│       └── pipeline/         # Preprocessing pipelines
│
├── notebooks/                 # Jupyter notebooks
│   ├── 01-EDA.ipynb          # Exploratory Data Analysis
│   ├── 02-preprocessing.ipynb # Data preprocessing
│   ├── 03-train.ipynb        # Model training and evaluation
│   └── test.py               # Service testing script
│
├── data/                      # Data storage
│   ├── raw/                  # Original datasets
│   │   └── fraudTrain.csv
│   └── processed/            # Processed datasets
│       ├── fraudTrain_processed.csv
│       ├── X_train_resampled.csv
│       └── resampled_data.pkl
│
├── frontend/                  # Streamlit UI
│   ├── main.py
│   └── Dockerfile
│
└── docker-compose.yml         # Multi-container orchestration
```

## 🔌 API Usage

### Predict Transaction Fraud

**Endpoint**: `POST /api/v1/predict`

**Request Body**:
```json
{
  "merchant": "Amazon",
  "category": "shopping_net",
  "amt": 130.5,
  "gender": "M",
  "city_pop": 100000,
  "job": "Engineer",
  "unix_time": 1700000000,
  "hour": 14,
  "dayofweek": 3,
  "month": 5,
  "is_weekend": 0,
  "distance": 12.4,
  "age": 32
}
```

**Response**:
```json
{
  "prediction": 0  // 0 = Legitimate, 1 = Fraud
}
```

### Test the Service

Run the test script:
```bash
python notebooks/test.py
```

This will:
1. Send a sample transaction to Redis queue
2. Wait for the model service to process it
3. Return the prediction result

## 🛠️ Development

### Local Development Setup

1. **Install Python dependencies**
```bash
# Backend
pip install -r backend/requirements.txt

# Model Service
pip install -r model-service/requirements.txt
```

2. **Run Jupyter notebooks**
```bash
cd notebooks
jupyter lab
```

3. **Start Redis locally**
```bash
docker run -d -p 6379:6379 redis:alpine
```

4. **Run services locally**
```bash
# Backend
cd backend
uvicorn src.main:app --reload --port 8000

# Model Service (separate terminal)
cd model-service
python src/main.py
```

### Training a New Model

1. Open `notebooks/03-train.ipynb`
2. Run all cells to train models
3. Best model is automatically saved to `model-service/artifacts/`
4. Rebuild model-service container:
```bash
docker-compose up --build model-service
```

## 🐳 Docker Configuration

### Build Individual Services

```bash
# Backend only
docker-compose up --build backend

# Model service only
docker-compose up --build model-service
```

### View Logs

```bash
# All services
docker-compose logs -f

# Specific service
docker-compose logs -f model-service
```

### Stop Services

```bash
# Graceful stop
docker-compose down

# Stop and remove volumes
docker-compose down -v
```

## 🧪 Testing

### Manual Testing

Use the provided test script:
```bash
python notebooks/test.py
```

### API Testing

Use curl or httpie:
```bash
curl -X POST http://localhost:8000/api/v1/predict \
  -H "Content-Type: application/json" \
  -d '{
    "merchant": "Amazon",
    "category": "shopping_net",
    "amt": 130.5,
    "gender": "M",
    "city_pop": 100000,
    "job": "Engineer",
    "unix_time": 1700000000,
    "hour": 14,
    "dayofweek": 3,
    "month": 5,
    "is_weekend": 0,
    "distance": 12.4,
    "age": 32
  }'
```

## 📈 Model Performance

The final Random Forest model was tuned using RandomizedSearchCV with:
- **Scoring metric**: F1-score (optimal for imbalanced classification)
- **Cross-validation**: 2-fold CV
- **Class balancing**: SMOTEENN preprocessing

Key metrics evaluated:
- **Precision**: Minimizing false positives (legitimate transactions flagged as fraud)
- **Recall**: Maximizing fraud detection (catching actual fraud cases)
- **F1-Score**: Harmonic mean of precision and recall

## 🔧 Configuration

### Environment Variables

**Backend** (`backend/.env`):
```env
APP_NAME=Credit Fraud Detection API
REDIS_HOST=redis
REDIS_PORT=6379
REDIS_DB=0
QUEUE_NAME=credit_fraud_queue
```

**Model Service** (`model-service/src/settings.py`):
```python
MODEL = "final_model.pkl"
PATH_MODEL = "artifacts/" + MODEL
REDIS_HOST = "redis"
REDIS_PORT = 6379
REDIS_DB = 0
REDIS_QUEUE = "credit_fraud_queue"
```

## 🚨 Common Issues

### 1. Model Service Not Responding
**Solution**: Check logs and ensure model artifacts exist:
```bash
docker-compose logs model-service
ls model-service/artifacts/
```

### 2. Redis Connection Failed
**Solution**: Ensure Redis is running:
```bash
docker exec -it redis redis-cli PING
# Should respond: PONG
```

### 3. Import Errors in Notebooks
**Solution**: Add project root to path:
```python
import sys, pathlib
sys.path.insert(0, str(pathlib.Path('..').resolve()))
```

### 4. Dockerfile Build Errors
**Solution**: Check that `COPY` paths are relative to build context:
```dockerfile
# Build from project root
docker build -f notebooks/Dockerfile -t notebook .
```

## 📝 Future Improvements

- [ ] Add model versioning and A/B testing
- [ ] Implement model monitoring and drift detection
- [ ] Add authentication and rate limiting to API
- [ ] Create comprehensive test suite
- [ ] Add CI/CD pipeline
- [ ] Implement feature store
- [ ] Add real-time dashboards for predictions
- [ ] Optimize model inference latency

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📧 Contact

For questions or feedback, please open an issue on GitHub.

---

**Built with**: Python, FastAPI, scikit-learn, Docker, Redis, Jupyter

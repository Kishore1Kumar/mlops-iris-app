# MLOps Iris Classification Project

A simple end-to-end MLOps project demonstrating:

- Machine Learning model training using Scikit-Learn
- Experiment tracking using MLflow
- Model serving using FastAPI
- Containerization using Docker
- CI/CD using GitHub Actions

---

## Architecture

```text
Developer
    ↓
GitHub
    ↓
GitHub Actions
    ↓
Model Training
    ↓
MLflow Tracking
    ↓
Docker Build
    ↓
FastAPI Model API
    ↓
Deployment (Local / Cloud)
```

## Project Structure

```text
mlops-iris-app/
├── src/
│   ├── __init__.py
│   ├── train.py
│   └── app.py
├── tests/
│   └── test_app.py
├── models/
├── mlruns/
├── requirements.txt
├── Dockerfile
├── README.md
└── .github/
    └── workflows/
        └── ci.yml
```

## Prerequisites

- Python 3.11+
- Git
- Docker Desktop
- GitHub Account

## Setup

### Clone Repository

```powershell
git clone <repository-url>
cd mlops-iris-app
```

### Create Virtual Environment

```powershell
python -m venv venv
.\venv\Scripts\activate
```

### Install Dependencies

```powershell
pip install -r requirements.txt
```

---

## Train Model

```powershell
python src/train.py
```

Expected output:

```text
Model trained successfully.
```

Model artifact:

```text
models/model.pkl
```

---

## View MLflow Experiments

Start MLflow UI:

```powershell
mlflow ui
```

Open:

```text
http://localhost:5000
```

Features:

- Experiment tracking
- Metrics
- Parameters
- Artifacts
- Model versions

---

## Run API

```powershell
uvicorn src.app:app --reload
```

Swagger UI:

```text
http://localhost:8000/docs
```

Health endpoint:

```text
GET /
```

Prediction endpoint:

```text
POST /predict
```

Sample request:

```json
{
  "features": [5.1, 3.5, 1.4, 0.2]
}
```

Sample response:

```json
{
  "prediction": 0
}
```

---

## Run Tests

```powershell
pytest -v
```

---

## Docker

### Build Image

```powershell
docker build -t mlops-iris-app .
```

### Run Container

```powershell
docker run -p 8000:8000 mlops-iris-app
```

Open:

```text
http://localhost:8000/docs
```

---

## CI/CD Pipeline

GitHub Actions pipeline performs:

1. Checkout source code
2. Install dependencies
3. Train ML model
4. Execute tests
5. Build Docker image

Workflow location:

```text
.github/workflows/ci.yml
```

---

## Future Enhancements

- Azure Container Registry (ACR)
- Azure Kubernetes Service (AKS)
- MLflow Model Registry
- Automated Model Retraining
- Data Drift Detection
- Prometheus Monitoring
- Grafana Dashboards
- Blue/Green Deployments
- Canary Releases

---

## Technology Stack

| Component | Technology |
|------------|------------|
| Language | Python |
| ML Framework | Scikit-Learn |
| API | FastAPI |
| Experiment Tracking | MLflow |
| Testing | Pytest |
| Containerization | Docker |
| CI/CD | GitHub Actions |
| Cloud (Future) | Azure / AWS |

---

## Learning Objectives

This project demonstrates:

- MLOps fundamentals
- Model lifecycle management
- Experiment tracking
- API deployment
- Docker containerization
- CI/CD automation
- Production-ready ML workflows

---

## Author

Kishore K

MLOps Learning Project
markdown
# Insurance Premium Category Predictor

An end-to-end Machine Learning web application that predicts an applicant's insurance premium tier (**Low**, **Medium**, or **High**) along with model confidence scores and class probability distributions. Built with **Scikit-Learn**, **FastAPI**, **Streamlit**, and **Docker**, and deployed to **Docker Hub** and **Render**.

---

## Live Links & Registry

* **Live Web App (Render):** `https://onrender.com` *(replace with your exact Render URL)*
* **Docker Hub Image:** [`vikicoder123/insurance-app:latest`](https://docker.com)

---

## System Architecture

```text
┌───────────────────────────┐        POST /predict (JSON)        ┌──────────────────────────────┐
│     Streamlit Web UI      │ ─────────────────────────────────► │       FastAPI Backend        │
│       (Port 8501)         │                                    │         (Port 8000)          │
│                           │ ◄───────────────────────────────── │                              │
│ • Dark-themed Risk Cards  │     Predicted Tier & Probabilities │ • Pydantic v2 Validation     │
│ • BMI & Tier Indicators   │                                    │ • On-the-fly Feature Eng.    │
│ • Probability Breakdown   │                                    │ • Scikit-Learn Pipeline      │
└───────────────────────────┘                                    └──────────────┬───────────────┘
                                                                                │
                                                                                ▼
                                                                 ┌──────────────────────────────┐
                                                                 │     models/best_model.pkl    │
                                                                 └──────────────────────────────┘
Use code with caution.

Key Features

• Automated Feature Engineering: Computes domain-specific risk features dynamically inside Pydantic v2 @computed_field properties before model inference:
	• bmi: Calculated from weight (kg) and height (m).
	• lifestyle_risk: Categorized into low, medium, or high based on smoking status and BMI thresholds.
	• age_group: Bucketed into young (<25), adult (25–44), middle_aged (45–59), and senior (60+).
	• city_tier: Maps Indian cities into Tier 1 (e.g., Mumbai, Delhi, Bangalore, Pune), Tier 2, or Tier 3.
• Strict Input Validation & Normalization: Validates age, weight, height, annual income (LPA), smoking status, and occupation (Literal), while automatically trimming and title-casing city names via @field_validator.
• RESTful Inference API: FastAPI backend with interactive Swagger documentation (/docs), health monitoring (/health), and typed response schemas (PredictedResponse).
• Interactive Analytics Dashboard: High-contrast dark-themed Streamlit frontend displaying color-coded risk badges, model confidence, BMI status, and ranked probability bars.
• Production Containerization: Lightweight single-container (~246 MB) and multi-container Docker Compose configurations for seamless local development and cloud deployment.

Tech Stack


Layer	Technologies
Machine Learning & Data
	Scikit-Learn, Pandas, NumPy, SciPy, Joblib, Pickle
Backend API
	FastAPI, Uvicorn, Pydantic v2
Frontend UI
	Streamlit, Requests
DevOps & Deployment
	Docker, Docker Compose, Docker Hub, Render, Git


Project Structure

Show Code
Download diagram SVG

Quick Start


Option 1: Run via Docker Hub (1 Command — No Clone Required)

Pull and start the full-stack application immediately:
bash
docker run -d -p 8501:8501 -p 8000:8000 --name insurance-app vikicoder123/insurance-app:latest
Use code with caution.
• Streamlit Web UI: http://localhost:8501
• FastAPI Swagger Docs: http://localhost:8000/docs
• Health Check Endpoint: http://localhost:8000/health

Option 2: Run Locally with Docker Compose

1. Clone the repository:bash
git clone https://github.com
cd insurance-premium-predictor
Use code with caution.
2. Build and launch both containers:bash
docker compose up --build
Use code with caution.

Option 3: Run Manually in a Python Virtual Environment

1. Create and activate a virtual environment:bash
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS / Linux:
source venv/bin/activate
Use code with caution.
2. Install dependencies:bash
pip install -r backend/requirements.txt
Use code with caution.
3. Start the FastAPI backend (Terminal 1):bash
cd backend
uvicorn app:app --reload --port 8000
Use code with caution.
4. Start the Streamlit frontend (Terminal 2):bash
cd backend
streamlit run frontend.py --server.port 8501
Use code with caution.

API Reference


GET /

Returns a human-readable service status message.

GET /health

Machine-readable health check used by container orchestrators and cloud platforms (e.g., Render, AWS).
json
{
  "status": "OK",
  "version": "1.0.0",
  "model_loaded": true
}
Use code with caution.

POST /predict

Evaluates applicant features and returns the predicted premium category and class probabilities.
Sample Request:
bash
curl -X POST "http://localhost:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{
    "age": 30,
    "weight": 65.0,
    "height": 1.7,
    "income_lpa": 10.0,
    "smoker": false,
    "city": "Mumbai",
    "occupation": "private_job"
  }'
Use code with caution.
Sample Response (200 OK):
json
{
  "predicted_category": "Low",
  "confidence": 0.749,
  "class_probabilities": {
    "High": 0.0224,
    "Low": 0.749,
    "Medium": 0.2286
  }
}
Use code with caution.
import os
from fastapi import FastAPI
from dotenv import load_dotenv
from app.api_tasks import router as tasks_router
from app.celery_worker import fetch_and_save_users_task
from app.ml_service import train_model_from_csv, predict_priority

# Initialize environment variables from .env file
load_dotenv()

# Create the main FastAPI application instance
app = FastAPI(
    title=os.getenv("PROJECT_NAME"),
    version=os.getenv("VERSION")
)

# Task 1 Routes
app.include_router(tasks_router)

# Task 2 Route: Trigger Automation
@app.post("/automation/fetch-users", tags=["Automation (Task 2)"])
def run_automation():
    """Endpoint to trigger the background Celery task."""
    task = fetch_and_save_users_task.delay()
    return {"task_id": task.id, "info": "Background task started"}

# Task 3: Machine Learning Endpoints
@app.post("/ml/train", tags=["Machine Learning (Task 3)"])
def train_ml_model():
    """
    Trigger model training using the provided CSV data.
    """
    # Using the CSV file
    csv_file = "tasks_data.csv"
    path = train_model_from_csv(csv_file)

    if path:
        return {"status": "success", "message": f"Model trained and saved to {path}"}
    return {"status": "error", "message": "Training CSV file not found"}

@app.get("/predict", tags=["Machine Learning (Task 3)"])
def predict_task_priority(description: str):
    """
    Predict if a task priority is 'high' or 'low' based on its description.
    """
    prediction = predict_priority(description)
    return {
        "task_description": description,
        "predicted_priority": prediction
    }

@app.get("/")
def root():
    return {"message": f"Welcome to {os.getenv('PROJECT_NAME')}"}
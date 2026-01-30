import os
import requests
import pandas as pd
from celery import Celery
from dotenv import load_dotenv

# Load environment variables (to get Redis URL and file paths)
load_dotenv()

# Initialize Celery app
celery_app = Celery(
    "worker",
    broker=os.getenv("CELERY_BROKER_URL"),
    backend=os.getenv("CELERY_RESULT_BACKEND")
)

@celery_app.task(name="fetch_and_save_users_task")
def fetch_and_save_users_task():
    """
    Background task: Fetch users from an external API and save them to CSV.
    """
    url = "https://jsonplaceholder.typicode.com/users"

    try:
        # Step 1: Get data from public API
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        users = response.json()

        # Step 2: Create DataFrame
        df = pd.DataFrame(users)

        # Step 3: Select columns (id, name, email)
        df_required = df[['id', 'name', 'email']]

        # Step 4: Ensure 'data' folder exists
        os.makedirs("data", exist_ok=True)

        # Step 5: Save to CSV
        csv_path = os.getenv("CSV_DATA_PATH")
        df_required.to_csv(csv_path, index=False)

        return {"status": "success", "message": f"Saved to {csv_path}"}

    except Exception as e:
        return {"status": "error", "message": str(e)}
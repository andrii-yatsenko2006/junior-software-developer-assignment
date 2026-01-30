import pandas as pd
import joblib
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

# Model path from environment variables
MODEL_PATH = os.getenv("ML_MODEL_PATH")

def train_model_from_csv(csv_path: str):
    """
    1. Load data from CSV
    2. Setup TF-IDF + Logistic Regression
    3. Train and save model.joblib
    """

    if not os.path.exists(csv_path):
        return None

    # Load dataset
    df = pd.read_csv(csv_path)

    # Define the pipeline
    # TfidfVectorizer converts text to numerical features
    model = Pipeline([
        ('tfidf', TfidfVectorizer()),
        ('clf', LogisticRegression())
    ])

    # Train the model
    model.fit(df['task_description'], df['priority'])

    # Persist the model to disk
    joblib.dump(model, MODEL_PATH)
    return MODEL_PATH

def predict_priority(description: str):
    """
    Load the trained model and predict priority for a given description.
    """
    if not os.path.exists(MODEL_PATH):
        return "Model not trained"

    # Load and run prediction
    model = joblib.load(MODEL_PATH)
    prediction = model.predict([description])[0]

    return prediction
# Junior Software Developer Assignment

This project is a comprehensive task management system developed as part of a technical assignment. It includes a RESTful API, background task automation with Celery/Redis, and a Machine Learning service for priority prediction.

## Project Structure
- **Task 1**: RESTful API using FastAPI with in-memory storage.
- **Task 2**: Automation script using Celery and Redis to fetch external users and save them to CSV.
- **Task 3**: Machine Learning integration for predicting task priority based on descriptions.

## Prerequisites
- Docker and Docker Compose installed on your system.
- Python 3.9+ (optional, for local development).

## Getting Started

### 1. Environment Configuration
Copy the provided `.env.example` to a new file named `.env` and adjust settings if necessary:
```bash
cp .env.example .env
```

### 2. Local Setup
If you wish to run scripts or tests locally, install the required dependencies:
```bash
pip install -r requirements.txt
```

### 3. Running with Docker
Build and start all services (API, Celery Worker, Redis) using a single command:
```bash
docker-compose up --build
```
The API will be available at http://localhost:8000

### 4. API Documentation
Once the containers are running, you can access the interactive Swagger documentation at: http://localhost:8000/docs

## Features & Usage
### Task Management (Task 1)
Use the `/tasks` endpoints to Create, Read, Update, and Delete tasks. Data is stored in memory as per requirements.

### Automation (Task 2)
The Celery worker handles the background process of fetching users from an external API and saving them to `data/users.csv`.

### Machine Learning (Task 3)
To use the priority prediction service, follow these steps:
1. Train the Model: Execute the `POST /ml/train` endpoint in Swagger. This uses `tasks_data.csv` to train the model and saves it as `model.joblib`.


2. Predict: Use the `GET /predict` endpoint. Enter a task description to receive a predicted priority (high/low).

## Running Tests
To run the unit tests for the API, you can use `pytest` inside the container or locally:
```bash
pytest tests/
```
# GitHub Cloud Connector

A simple FastAPI-based Cloud Connector that integrates with the GitHub API. This project demonstrates authentication using Personal Access Tokens (PAT), external API integration, error handling, and structured code architecture.

## Features
- **Fetch Repositories**: List recently updated repositories for the authenticated user.
- **List Issues**: Fetch issues from a designated repository.
- **Create Issue**: Create a new issue in a specific repository.
- **Modern Stack**: Built with Python 3, FastAPI, httpx, and Pydantic.
- **Code Quality**: Clean architecture, dependency injection, intuitive error handling.

## Prerequisites
- Python 3.8+
- A valid GitHub Personal Access Token (PAT) with `repo` and `read:user` permissions.

## Setup Instructions

1. **Clone the repository** (if you have this in a version control system) or navigate to the project directory:
   ```bash
   cd BackEnd
   ```

2. **Create a virtual environment (optional but recommended)**:
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install the dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**:
   Copy `.env.example` to a new file named `.env`:
   ```bash
   # On Windows (Command Prompt):
   copy .env.example .env
   # On macOS/Linux:
   cp .env.example .env
   ```
   Open `.env` and assign your GitHub PAT:
   ```env
   GITHUB_PAT=ghp_your_actual_token_here
   ```

## How to Run

1. Start the FastAPI application:
   ```bash
   python main.py
   # Or using uvicorn directly:
   # uvicorn main:app --reload
   ```

2. The server will launch at `http://127.0.0.1:8000`.

## API Documentation

FastAPI automatically generates interactive interactive API documentation.
Open your browser and navigate to:
- **Swagger UI / API Endpoints**: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- **ReDoc**: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

## Exposed Endpoints

### 1. Root
- **GET /**
  Redirects to Swagger documentation.

### 2. Repositories
- **GET /api/v1/repos**
  Fetches a list of repositories for the authenticated user.

### 3. Issues
- **GET /api/v1/repos/{owner}/{repo}/issues**
  Lists all issues from a designated repository.
- **POST /api/v1/repos/{owner}/{repo}/issues**
  Creates a new issue in a specified repository.
  - **Body Example**:
    ```json
    {
      "title": "Bug: Fix the navigation bar",
      "body": "The navigation bar is not completely responsive on mobile."
    }
    ```

## Architecture

The connector utilizes a modular fastAPI folder layout:
- `main.py`: Application entry point.
- `app/api/endpoints.py`: Defines the routing paths.
- `app/core/config.py`: Environment configuration via Pydantic settings.
- `app/schemas/github.py`: Data models / schemas for validation.
- `app/services/github_client.py`: Reusable async client responsible for interacting with GitHub's REST API. 

## Error Handling

Standard HTTP errors from GitHub's API are trapped and bubbled up as `fastapi.HTTPException` for uniform, JSON-rendered responses containing accurate status codes.

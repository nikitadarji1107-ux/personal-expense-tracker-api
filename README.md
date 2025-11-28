# Personal Expense Tracker API

A robust RESTful API for tracking personal expenses, built with FastAPI, SQLAlchemy, and MySQL.

## Features

- **CRUD Operations**: Create, Read, Update, and Delete expenses.
- **Reporting**: Generate monthly and category-wise spending reports with currency formatting.
- **Search**: Retrieve all expenses with detailed information (User, Category, Payment Method).
- **Swagger UI**: Interactive API documentation available at `/docs`.
- **Database Persistence**: Uses MySQL for reliable data storage.

## Tech Stack

- **Framework**: [FastAPI](https://fastapi.tiangolo.com/)
- **Database**: MySQL
- **ORM**: [SQLAlchemy](https://www.sqlalchemy.org/)
- **Testing**: [pytest](https://docs.pytest.org/)

## Prerequisites

- Python 3.8+
- MySQL Server installed and running

## Installation

1.  **Clone the repository** (or download the source code):
    ```bash
    git clone <repository-url>
    cd Expense_tracker
    ```

2.  **Create and activate a virtual environment**:
    ```bash
    python -m venv venv
    # Windows
    .\venv\Scripts\activate
    # Linux/macOS
    source venv/bin/activate
    ```

3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Database Configuration**:
    - Ensure your MySQL server is running.
    - Create a database named `expense` (or update `DATABASE_URL` in `app/database.py`).
    - The application will automatically create the necessary tables on the first run.

## Running the Application

Start the development server using Uvicorn:

```bash
uvicorn app.expense:app --reload
  #I am using uvicorn app.expense:app --reload --port 8080 to run an application on 8080 port
```

The API will be available at `http://127.0.0.1:8000`.

## API Documentation

Interactive API documentation (Swagger UI) is available at:

`http://127.0.0.1:8000/docs`

## Running Tests

The project includes a comprehensive test suite using `pytest`. 

To run the tests:

```bash
python -m pytest
```


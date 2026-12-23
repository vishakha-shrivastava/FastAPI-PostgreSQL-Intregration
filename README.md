Task Management REST API

1. Project Description

The Task Management REST API is a backend application developed using FastAPI and PostgreSQL.

It allows users to create, retrieve, update, delete, filter, and sort tasks. Task information is stored permanently in a PostgreSQL database using SQLAlchemy ORM.

The API also supports priority-based sorting, where tasks are arranged in the following order:

High → Medium → Low

2. Technologies Used

Python 

FastAPI 

PostgreSQL 

SQLAlchemy  

Pydantic 

Uvicorn 

python-dotenv

3. Basic project Structure

main.py – Defines FastAPI application and API endpoints.

database.py – Configures PostgreSQL connection and database sessions.

models.py – Defines SQLAlchemy database models.

schemas.py – Defines Pydantic schemas for request validation and API responses.

.env – Stores database connection credentials and environment variables.

.env.example – Provides placeholder environment configuration.

.gitignore – Specifies files and folders that should not be tracked by Git.

requirements.txt – Contains the Python dependencies required to run the application.

README.md – Provides project information and setup instructions.

4. Installation and setup

Step 1. Create a Virtual Environment

python -m venv venv

Step 2. Activate the virtual environment on Windows:

venv\Scripts\activate

Step 3. Install Dependencies

Install all required Python packages using requirements.txt:

pip install -r requirements.txt

Step 4. Create the PostgreSQL Database

Open pgAdmin or PostgreSQL and create a database named:
CREATE DATABASE task_management;

5. Database Configuration

This project uses PostgreSQL as its database.

Create a PostgreSQL database for the application.

Database credentials are stored in a .env file instead of being hardcoded in Python files.

Example .env configuration:

DATABASE_URL=postgresql://username:password@localhost:5432/task_management

Replace the username, password, and database name with your actual PostgreSQL credentials.

The .env.example file contains placeholder values to help other developers configure their environment.

6. Run the Application

Start the FastAPI application using Uvicorn:

uvicorn main:app --reload

The application will run at:

http://127.0.0.1:8000

7. API Documentation

FastAPI provides interactive API documentation through Swagger UI.

Open the following URL in your browser:

http://127.0.0.1:8000/docs

You can use Swagger UI to test all available API endpoints.

1. Filtering Tasks

Filter tasks by priority: GET /tasks?priority=high

Filter tasks by completion status: GET /tasks?completed=true

Combine both filters: GET /tasks?priority=high&completed=false


2. Priority-Based Sorting

Sort tasks by priority:GET /tasks?sort_by=priority

The sorting order is:

High

Medium

Low

If multiple tasks have the same priority, they are sorted by task ID in ascending order.

Filtering and sorting can also be combined: GET /tasks?sort_by=priority


8. Testing

The application can be tested using Swagger UI (/docs) or another API testing tool.

The following operations should be tested:

1.Create a new task.

2.Retrieve all tasks.

3.Retrieve a task using its ID.

4.Update task details.

5.Delete an existing task.

6.Filter tasks by priority.

7.Filter tasks by completion status.

8.Sort tasks by priority.

9.Combine filtering and sorting.

10.Verify validation errors for invalid task data.

11.Verify 404 responses for nonexistent task IDs.

12.Restart the application and confirm that saved tasks remain available in PostgreSQL.


Task Management REST API

1. Project Description

The Task Management REST API is a backend application developed using FastAPI and PostgreSQL.

It allows users to create, retrieve, update, delete, filter, and sort tasks. Task information is stored permanently in a PostgreSQL database using SQLAlchemy ORM.

The API also supports priority-based sorting, where tasks are arranged in the following order:

High → Medium → Low


2. Database Configuration

This project uses PostgreSQL as its database.

Create a PostgreSQL database for the application.

Database credentials are stored in a .env file instead of being hardcoded in Python files.

Example .env configuration:

DATABASE_URL=postgresql://username:password@localhost:5432/task_management

Replace the username, password, and database name with your actual PostgreSQL credentials.

The .env.example file contains placeholder values to help other developers configure their environment.

3. Step 4: Configure Environment Variables

Create a .env file in the project root directory.

Add your PostgreSQL database connection URL:

DATABASE_URL=
postgresql://username:password@localhost:5432/task_management

Step 5: Run the Application

Start the FastAPI application using Uvicorn:

uvicorn main:app --reload

The application will run at:

http://127.0.0.1:8000

4. API Documentation

FastAPI provides interactive API documentation through Swagger UI.

Open the following URL in your browser:

http://127.0.0.1:8000/docs

You can use Swagger UI to test all available API endpoints.

Filtering Tasks

Filter tasks by priority:

GET /tasks?priority=high

Filter tasks by completion status:

GET /tasks?completed=true

Both filters can be used together:

GET /tasks?priority=high&completed=false

Priority-Based Sorting

Sort tasks according to priority:

GET /tasks?sort_by=priority

The sorting order is:

High

Medium

Low

Tasks with the same priority are sorted by their ID in ascending order.

Filtering and sorting can also be combined:

GET /tasks?completed=false&sort_by=priority

5. Testing

The application can be tested using Swagger UI (/docs) or another API testing tool.

The following operations should be tested:

Create a new task.

Retrieve all tasks.

Retrieve a task using its ID.

Update task details.

Delete an existing task.

Filter tasks by priority.

Filter tasks by completion status.

Sort tasks by priority.

Combine filtering and sorting.

Verify validation errors for invalid task data.

Verify 404 responses for nonexistent task IDs.

Restart the application and confirm that saved tasks remain available in PostgreSQL.


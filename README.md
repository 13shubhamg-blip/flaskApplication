# flaskApplication

# Task 1 Basic Flask Application

## Features
- local web application deployment on 'localhost' post '5000'
- Root endpoint '/' deplays 'Welcome to the App'
![alt text](image-1.png)
- Root endpoint '/health' displays 'App is running'
![alt text](image-2.png)

## Prerequisites
- Python 3.x
- Flask
- Git
- GitHub account
- Code editor (VS Code recommended)

## installation & setup
1. navigate to project directory
cd \Shubham Gupta\Flask\assignment\FlaskApplication\flaskApplication

2. install flask and activate virtual env
- pip install -r requirements.txt
- python -m venv venv .\venv\Scripts\Activate.ps1

3. run the application
python app.py

# Task 2 Password manager

## features
- stores in-memory data in json format
- root endpoint '/debug/users' returns data stored in json usin GET method
![alt text](image-3.png)

- root endpoint '/register' stores data in dictionary in key value pair
![alt text](image-4.png)
# Iris Flower Classification App

A Django web application that uses K-Nearest Neighbors (KNN) machine learning algorithm to classify Iris flowers based on their sepal and petal measurements.

## Features

- Uses scikit-learn's KNN model to predict Iris flower species
- Achieves over 90% classification accuracy (currently: 100%)
- Simple and intuitive web interface for inputting measurements
- Displays recent predictions

## Dataset

The application uses the classic Iris dataset from scikit-learn, which includes:

- Features: sepal length, sepal width, petal length, petal width (all in cm)
- Target: Iris species (setosa, versicolor, virginica)

## Setup and Running

1. Clone the repository
2. Install dependencies:
   ```
   pip install django scikit-learn numpy pandas matplotlib
   ```
3. Run migrations:
   ```
   python manage.py migrate
   ```
4. Start the development server:
   ```
   python manage.py runserver
   ```
5. Open your browser and navigate to `http://127.0.0.1:8000/`

## How It Works

1. Enter the sepal and petal measurements in the form
2. The app passes these values to a pre-trained KNN model
3. The model predicts the Iris species based on the closest neighbors in the training data
4. The prediction is displayed on the page and saved to the database

## Technologies Used

- Django: Web framework
- scikit-learn: Machine learning library for KNN implementation
- Bootstrap: Frontend styling
- SQLite: Database for storing predictions 
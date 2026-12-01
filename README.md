# SMS Spam Detection System

## About the Project

An SMS Spam Detection System built using Machine Learning to classify text messages as Spam or Ham (Not Spam).

The system predicts the message category and displays the prediction confidence.

## Features

- Detects Spam and Ham messages.
- Displays prediction confidence in percentage.
- Uses TF-IDF for text feature extraction.
- Provides an interactive web interface.
- Includes input validation for empty messages.

## Machine Learning

- Dataset: SMS Spam Collection
- Text Vectorization: TF-IDF
- Algorithms tested: Logistic Regression, KNN, SVM, Random Forest
- Final Model: Logistic Regression

## Technologies Used

- Python
- Machine Learning
- Scikit-learn
- TF-IDF
- FastAPI
- HTML
- CSS
- JavaScript
- Bootstrap

## Project Structure

```text
Spam Detector/
├── backend/
│   ├── main.py
│   ├── spam_model.pkl
│   ├── vectorizer.pkl
│   └── detector_building.ipynb
├── frontend/
│   └── index.html
└── requirements.txt
```

## How to Run

1. Install the required packages:
   pip install -r requirements.txt

2. Open the backend folder in the terminal.

3. Run the application:
   uvicorn main:app --reload

4. Open http://127.0.0.1:8000 in your browser.

## Author

Developed as a Machine Learning project.

# SMS Spam Detection System

An AI/ML-based SMS Spam Detection System that classifies text messages as **Spam** or **Ham (Not Spam)** using Machine Learning.

## Project Overview

This project uses Natural Language Processing (NLP) and Machine Learning techniques to identify unwanted or fraudulent SMS messages. Users can enter a message and receive a prediction along with its confidence percentage.

## Features

- SMS classification into Spam or Ham
- Text preprocessing using TF-IDF Vectorization
- Machine Learning-based prediction
- Confidence percentage for predictions
- Simple and user-friendly web interface
- FastAPI backend integration
- Input validation for empty messages

## Machine Learning Model

Multiple classification algorithms were tested and evaluated.

The final selected model is **Support Vector Machine (SVM) with RBF Kernel**.

### Model Performance

| Evaluation Metric | Score |
|---|---:|
| Accuracy | 98% |
| Spam Precision | 99% |
| Spam Recall | 87% |
| Spam F1-Score | 93% |

The model was trained and evaluated using a dataset containing 5,572 SMS messages.

### Dataset Distribution

- Ham messages: 4,825
- Spam messages: 747

## Technologies Used

- **Programming Language:** Python
- **Machine Learning:** Scikit-learn
- **NLP:** TF-IDF Vectorizer
- **Backend:** FastAPI
- **Frontend:** HTML, CSS, JavaScript, Bootstrap
- **Data Handling:** Pandas
- **Model Storage:** Pickle
- **Development Tools:** Jupyter Notebook, VS Code

## Project Structure

```text
SMS-Spam-Detection/
│
├── backend/
│   ├── main.py
│   ├── spam_model.pkl
│   ├── vectorizer.pkl
│   └── detector_building.ipynb
│
├── frontend/
│   └── index.html
│
├── dataset/
│   └── SMSSpamCollection.tsv
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Execution

### 1. Clone the Repository

```bash
git clone https://github.com/harshadapadwal0305/SMS-Spam-Detection.git
```

### 2. Navigate to the Project Folder

```bash
cd SMS-Spam-Detection
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the FastAPI Server

```bash
cd backend
python -m uvicorn main:app --reload
```

### 5. Open the Application

Open your browser and visit:

```text
http://127.0.0.1:8000
```

FastAPI documentation:

```text
http://127.0.0.1:8000/docs
```

## How It Works

1. The user enters an SMS message.
2. The text is transformed into numerical features using TF-IDF.
3. The trained SVM RBF model analyzes the message.
4. The system predicts whether the message is Spam or Ham.
5. The prediction and confidence percentage are displayed.

## Project Objective

The main objective of this project is to develop a machine learning-based system that can automatically detect spam messages and help users identify potentially unwanted or fraudulent SMS messages.

## Author

**Harshada Padwal**

# Airline Sentiment Classifier API

## Project Overview

This project includes the end-to-end development of a Natural Language Processing (NLP) solution for sentiment classification of airline customer reviews.

The system includes:

- Data preprocessing and exploratory data analysis (EDA)
- Text vectorization using TF-IDF
- Supervised Machine Learning model (Logistic Regression)
- Model evaluation and performance analysis
- Model serialization
- Deployment-ready REST API built with *FastAPI*

## Technical Stack

- Python
- Pandas & NumPy
- Scikit-learn
- TF-IDF Vectorization
- Logistic Regression
- FastAPI
- Uvicorn
- Joblib

---

## Machine Learning Pipeline

1. Data Cleaning & Preparation
2. Train/Test Split
3. Text Vectorization (TF-IDF)
4. Model Training
5. Evaluation (Precision, Recall, F1-score)
6. Model Serialization (.pkl)
7. API Deployment

---

## Running the Project

### 1️. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Run de API

```bash
uvicorn app.main:app --reload
```

### 3. Access interactive API documentation

```bash
http://127.0.0.1:8000/docs
```

### Example

  POST /predict

```json
{
  "text": "The flight was delayed and the service was terrible."
}
``` 

  Example Response:

```
{
  "sentiment": "negative"
}
``` 

## Author

Nerea Valdés Egocheaga
Frontend Developer transitioning into Data & AI Engineering


## Future Improvements

- Hyperparameter optimization
- Advanced NLP techniques (word embeddings / transformers)
- Docker containerization
- Cloud deployment (AWS / Azure)
- CI/CD integration
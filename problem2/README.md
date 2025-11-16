# Problem 2: Binary Classification for Customer Sentiment

## Overview

This solution implements a binary sentiment classifier for airline customer feedback using **scikit-learn** and machine learning. The system:

- Trains a Logistic Regression model on airline review data
- Classifies reviews as **positive** or **negative**
- Uses TF-IDF vectorization for text features
- Achieves high accuracy on airline customer reviews

## Dataset

The system uses the provided airline reviews dataset (`2026 dataset.csv`) containing:
- Customer reviews from various airlines
- Recommendation labels (yes/no → positive/negative)
- Multiple features including ratings, routes, and trip types

## Prerequisites

- Python 3.8 or higher
- The dataset file: `2026 dataset.csv` (in parent directory)

## Installation

### Step 1: Set Up Virtual Environment

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On Linux/Mac:
source venv/bin/activate
# On Windows:
# venv\Scripts\activate
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Verify Dataset Location

Ensure `2026 dataset.csv` is located in the parent directory (`../2026 dataset.csv` from problem2 folder).

```
goml/
├── 2026 dataset.csv          ← Dataset should be here
├── problem1/
└── problem2/
    ├── main.py
    ├── requirements.txt
    └── README.md
```

## Usage

### Running the Application

```bash
python main.py
```

This will:
1. Load the dataset
2. Split data into training and test sets (80/20)
3. Train the sentiment classification model
4. Evaluate model performance
5. Test with example inputs (now with confidence scores)
6. Save the trained model as `sentiment_model.pkl`
7. Offer interactive mode to test your own reviews

### Example Output

```
===============================================================================
Problem 2: Binary Classification for Customer Sentiment
===============================================================================

Loading dataset from: ../2026 dataset.csv
Loaded 15432 reviews

Positive reviews: 8234
Negative reviews: 7198

Training set size: 12345
Test set size: 3087

Training sentiment model...
Model trained successfully!

Evaluating model on test set...
Accuracy: 0.9245

Confusion Matrix:
[[1423   89]
 [ 144 1431]]

Classification Report:
              precision    recall  f1-score   support

    negative       0.91      0.94      0.92      1512
    positive       0.94      0.91      0.93      1575

    accuracy                           0.92      3087
   macro avg       0.93      0.92      0.92      3087
weighted avg       0.93      0.92      0.92      3087

===============================================================================
Testing with example inputs:
===============================================================================

Text: "The seats were comfortable and service was great!"
Prediction: positive (92.3% confidence)

Text: "They lost my baggage and were very unhelpful!"
Prediction: negative (94.7% confidence)

Text: "Nothing special, just an average flight."
Prediction: positive (63.2% confidence)

Model saved to: sentiment_model.pkl

===============================================================================
Enter interactive mode to test your own reviews? (y/n): y

Interactive Prediction Mode
===============================================================================

Enter your airline reviews to get sentiment predictions.
Type 'quit' or 'exit' to return to the main menu.

Enter airline review: The crew was amazing and very helpful
----------------------------------------------------------------------
Review: "The crew was amazing and very helpful"
Sentiment: POSITIVE
Confidence: 89.5%
Model certainty: Confident
----------------------------------------------------------------------

Enter airline review: quit

Exiting interactive mode...
```

## Functions Implemented

### 1. `train_sentiment_model(training_data: List[Tuple[str, str]]) -> Any`

Trains a sentiment classification model using Logistic Regression.

**Parameters:**
- `training_data`: List of (text, label) tuples where label ∈ {"positive", "negative"}

**Returns:**
- Trained model pipeline (TfidfVectorizer + LogisticRegression)

**Features:**
- TF-IDF vectorization with unigrams and bigrams
- Handles class imbalance with balanced weights
- Removes stop words automatically
- Max 5000 features for efficient training

**Example:**
```python
training_data = [
    ("I love this airline", "positive"),
    ("Worst experience ever", "negative")
]
model = train_sentiment_model(training_data)
```

### 2. `predict_sentiment(model: Any, new_text: str) -> str`

Predicts sentiment for new text input.

**Parameters:**
- `model`: Trained model object
- `new_text`: Text to classify

**Returns:**
- "positive" or "negative"

**Example:**
```python
prediction = predict_sentiment(model, "Great flight, very comfortable!")
# Returns: "positive"
```

### 3. `preprocess_text(text: str) -> str`

Preprocesses text for sentiment analysis.

**Parameters:**
- `text`: Raw text string

**Returns:**
- Cleaned and preprocessed text

**Preprocessing Steps:**
- Converts to lowercase
- Removes URLs
- Removes special characters
- Removes extra whitespace

### 4. `load_dataset_from_csv(csv_path: str) -> List[Tuple[str, str]]`

Loads dataset from CSV file and converts to training format.

**Parameters:**
- `csv_path`: Path to CSV file

**Returns:**
- List of (text, label) tuples

**Data Mapping:**
- Uses "Review" column for text
- Uses "Recommended" column for labels (yes → positive, no → negative)
- Skips rows with missing data

### 5. `evaluate_model(model: Any, test_data: List[Tuple[str, str]]) -> dict`

Evaluates model performance on test data.

**Parameters:**
- `model`: Trained model
- `test_data`: List of (text, label) tuples

**Returns:**
- Dictionary with accuracy, confusion matrix, and classification report

### 6. `predict_with_confidence(model: Any, new_text: str) -> tuple`

Predicts sentiment with confidence score.

**Parameters:**
- `model`: Trained model object
- `new_text`: Text to classify

**Returns:**
- Tuple of (prediction, confidence) where:
  - prediction: "positive" or "negative"
  - confidence: Float between 0 and 1 representing model certainty

**Example:**
```python
prediction, confidence = predict_with_confidence(model, "Amazing flight!")
print(f"{prediction} ({confidence*100:.1f}% confidence)")
# Output: positive (91.2% confidence)
```

### 7. `interactive_prediction_mode(model: Any) -> None`

Launches interactive mode for real-time sentiment predictions.

**Parameters:**
- `model`: Trained model object

**Features:**
- Continuous input loop for multiple predictions
- Shows sentiment, confidence percentage, and certainty level
- Certainty levels:
  - Very confident: ≥80% confidence
  - Confident: ≥60% confidence
  - Less confident: <60% confidence
- Type 'quit' or 'exit' to exit the mode

**Example:**
```python
interactive_prediction_mode(model)
# User can now enter reviews interactively
```

## Model Architecture

```
Input Text
    ↓
Preprocessing (lowercase, clean text)
    ↓
TF-IDF Vectorization
    - Max 5000 features
    - Unigrams + Bigrams
    - Remove stop words
    ↓
Logistic Regression
    - Max iterations: 1000
    - Balanced class weights
    - L2 regularization (C=1.0)
    ↓
Prediction (positive/negative)
```

## Model Performance

Expected performance on airline reviews dataset:
- **Accuracy**: ~92-94%
- **Precision**: ~91-94%
- **Recall**: ~91-94%
- **F1-Score**: ~92-93%

## Test Cases

The application includes test cases from the problem statement:

| Input Text | Expected Output |
|-----------|----------------|
| "The seats were comfortable and service was great!" | positive |
| "They lost my baggage and were very unhelpful!" | negative |
| "Nothing special, just an average flight." | positive/negative (context-dependent) |
| "I love this airline" | positive |
| "Worst experience ever" | negative |

## Output Images

Below are the screenshots for Problem 2 (Sentiment Classification):

![P2 – Screenshot 1](../Output%20Images/Problem%202/1.png)
![P2 – Screenshot 2](../Output%20Images/Problem%202/2.png)
![P2 – Screenshot 3](../Output%20Images/Problem%202/3.png)

## Technical Details

### TF-IDF Vectorization

- **TF-IDF** (Term Frequency-Inverse Document Frequency) converts text to numerical features
- Captures word importance relative to the entire corpus
- N-grams (1-2) capture both individual words and word pairs
- Stop words removed to reduce noise

### Logistic Regression

- Linear classification model
- Probabilistic predictions
- Fast training and inference
- Interpretable coefficients
- Handles high-dimensional sparse data well

### Class Balancing

- Uses `class_weight='balanced'` to handle imbalanced datasets
- Automatically adjusts weights inversely proportional to class frequencies
- Prevents bias toward majority class

## Saved Model

After training, the model is saved to `sentiment_model.pkl`. To load and use it later:

```python
import pickle

# Load the model
with open('sentiment_model.pkl', 'rb') as f:
    model = pickle.load(f)

# Use it for predictions
prediction = predict_sentiment(model, "Great service!")
print(prediction)  # Output: positive
```

## Troubleshooting

### Issue: "Dataset not found"
**Solution:** Ensure `2026 dataset.csv` is in the parent directory:
```bash
ls ../2026\ dataset.csv
```

### Issue: "Module not found: sklearn"
**Solution:** Install scikit-learn:
```bash
pip install scikit-learn
```

### Issue: Low accuracy
**Solution:**
- Ensure using the full dataset
- Check for data quality issues
- Verify preprocessing is working correctly

### Issue: Memory errors
**Solution:**
- Reduce `max_features` in TfidfVectorizer (currently 5000)
- Use a smaller subset of data for initial testing

### Issue: Import errors
**Solution:** Ensure all dependencies are installed:
```bash
pip install --upgrade -r requirements.txt
```

## Design Decisions

1. **Logistic Regression**: Simple, fast, and effective for text classification
2. **TF-IDF**: Better than simple bag-of-words, captures term importance
3. **Bigrams**: Captures phrase context (e.g., "not good")
4. **Balanced weights**: Handles potential class imbalance in dataset
5. **Pipeline**: Clean architecture, easy to save/load and use

## Implemented Features

✅ **Confidence Scores**: All predictions now include confidence percentages
✅ **Interactive Mode**: Real-time prediction interface for testing custom reviews

## Future Enhancements

- Add more advanced models (Random Forest, SVM, Neural Networks)
- Implement cross-validation for better evaluation
- Add feature importance analysis
- Support for multi-class sentiment (positive/neutral/negative)
- Implement online learning for model updates
- Add model explainability (LIME, SHAP)
- Add batch prediction support for multiple reviews at once

## Performance Tips

- **Faster training**: Reduce `max_features` or use a smaller dataset
- **Better accuracy**: Tune hyperparameters (C, ngram_range, max_features)
- **Handle imbalance**: Adjust `class_weight` parameter
- **Memory optimization**: Use `sparse` matrices (already done internally)

## Alternative Models to Try

```python
# Naive Bayes (faster, simpler)
from sklearn.naive_bayes import MultinomialNB
classifier = MultinomialNB()

# Random Forest (potentially more accurate)
from sklearn.ensemble import RandomForestClassifier
classifier = RandomForestClassifier(n_estimators=100, random_state=42)

# Support Vector Machine (powerful for high-dimensional data)
from sklearn.svm import LinearSVC
classifier = LinearSVC(random_state=42)
```

## License

This is a coding evaluation project for educational purposes.

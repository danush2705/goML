"""
Problem 2: Binary Classification for Customer Sentiment
Using scikit-learn for sentiment analysis on airline reviews
"""

import pandas as pd
import numpy as np
from typing import List, Tuple, Any
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
from sklearn.pipeline import Pipeline
import re
import pickle
import os


def preprocess_text(text: str) -> str:
    """
    Preprocess text for sentiment analysis.

    Args:
        text: Raw text string

    Returns:
        Cleaned and preprocessed text
    """
    if not isinstance(text, str):
        return ""

    # Convert to lowercase
    text = text.lower()

    # Remove URLs
    text = re.sub(r'http\S+|www\S+|https\S+', '', text, flags=re.MULTILINE)

    # Remove special characters but keep basic punctuation
    text = re.sub(r'[^a-zA-Z0-9\s.,!?]', '', text)

    # Remove extra whitespace
    text = ' '.join(text.split())

    return text


def train_sentiment_model(training_data: List[Tuple[str, str]]) -> Any:
    """
    Train a sentiment classification model.

    Args:
        training_data: List of (text, label) tuples where label is "positive" or "negative"

    Returns:
        Trained model pipeline containing TfidfVectorizer and LogisticRegression
    """
    # Separate texts and labels
    texts = [preprocess_text(text) for text, _ in training_data]
    labels = [label for _, label in training_data]

    # Create a pipeline with TF-IDF vectorizer and Logistic Regression
    model = Pipeline([
        ('tfidf', TfidfVectorizer(
            max_features=5000,
            ngram_range=(1, 2),  # Use unigrams and bigrams
            min_df=2,  # Ignore terms that appear in less than 2 documents
            max_df=0.8,  # Ignore terms that appear in more than 80% of documents
            stop_words='english'
        )),
        ('classifier', LogisticRegression(
            max_iter=1000,
            C=1.0,
            random_state=42,
            class_weight='balanced'  # Handle imbalanced classes
        ))
    ])

    # Train the model
    model.fit(texts, labels)

    return model


def predict_sentiment(model: Any, new_text: str) -> str:
    """
    Predict sentiment for new text.

    Args:
        model: Trained model pipeline
        new_text: Text to classify

    Returns:
        "positive" or "negative" based on the model's prediction
    """
    # Preprocess the input text
    processed_text = preprocess_text(new_text)

    # Make prediction
    prediction = model.predict([processed_text])[0]

    return prediction


def predict_with_confidence(model: Any, new_text: str) -> tuple:
    """
    Predict sentiment with confidence score.

    Args:
        model: Trained model pipeline
        new_text: Text to classify

    Returns:
        Tuple of (prediction, confidence) where confidence is a float between 0 and 1
    """
    # Preprocess the input text
    processed_text = preprocess_text(new_text)

    # Make prediction
    prediction = model.predict([processed_text])[0]

    # Get probability scores
    probabilities = model.predict_proba([processed_text])[0]

    # Confidence is the maximum probability
    confidence = max(probabilities)

    return prediction, confidence


def load_dataset_from_csv(csv_path: str) -> List[Tuple[str, str]]:
    """
    Load dataset from CSV file and convert to training format.

    Args:
        csv_path: Path to the CSV file

    Returns:
        List of (text, label) tuples
    """
    # Read CSV file
    df = pd.read_csv(csv_path)

    # Use 'Review' column for text and 'Recommended' for label
    # Convert 'yes' to 'positive' and 'no' to 'negative'
    training_data = []

    for _, row in df.iterrows():
        review = row.get('Review', '')
        recommended = row.get('Recommended', '')

        # Skip rows with missing data
        if pd.isna(review) or pd.isna(recommended) or review == '' or recommended == '':
            continue

        # Convert recommendation to sentiment label
        label = 'positive' if str(recommended).lower() == 'yes' else 'negative'

        training_data.append((str(review), label))

    return training_data


def evaluate_model(model: Any, test_data: List[Tuple[str, str]]) -> dict:
    """
    Evaluate the model on test data.

    Args:
        model: Trained model
        test_data: List of (text, label) tuples

    Returns:
        Dictionary containing evaluation metrics
    """
    texts = [text for text, _ in test_data]
    true_labels = [label for _, label in test_data]

    predictions = [predict_sentiment(model, text) for text in texts]

    accuracy = accuracy_score(true_labels, predictions)
    conf_matrix = confusion_matrix(true_labels, predictions)
    report = classification_report(true_labels, predictions)

    return {
        'accuracy': accuracy,
        'confusion_matrix': conf_matrix,
        'classification_report': report
    }


def interactive_prediction_mode(model: Any):
    """
    Interactive mode where users can test their own airline reviews.

    Args:
        model: Trained sentiment classification model
    """
    print("\n" + "=" * 80)
    print("Interactive Prediction Mode")
    print("=" * 80)
    print("\nEnter your airline reviews to get sentiment predictions.")
    print("Type 'quit' or 'exit' to return to the main menu.\n")

    while True:
        try:
            # Get user input
            user_review = input("Enter airline review: ").strip()

            # Check for exit commands
            if user_review.lower() in ['quit', 'exit', 'q']:
                print("\nExiting interactive mode...\n")
                break

            # Skip empty input
            if not user_review:
                print("Please enter a review.\n")
                continue

            # Make prediction
            prediction, confidence = predict_with_confidence(model, user_review)

            # Display results
            print("\n" + "-" * 70)
            print(f"Review: \"{user_review}\"")
            print(f"Sentiment: {prediction.upper()}")
            print(f"Confidence: {confidence*100:.1f}%")

            # Add interpretation
            if confidence >= 0.8:
                certainty = "Very confident"
            elif confidence >= 0.6:
                certainty = "Confident"
            else:
                certainty = "Less confident"

            print(f"Model certainty: {certainty}")
            print("-" * 70)
            print()

        except KeyboardInterrupt:
            print("\n\nExiting interactive mode...\n")
            break
        except Exception as e:
            print(f"\nError processing review: {str(e)}")
            print("Please try again.\n")


def main():
    """Train and test the sentiment classification model"""
    print("=" * 80)
    print("Problem 2: Binary Classification for Customer Sentiment")
    print("=" * 80)
    print()

    # Path to dataset
    dataset_path = "../2026 dataset.csv"

    if not os.path.exists(dataset_path):
        print(f"Error: Dataset not found at {dataset_path}")
        print("Please ensure the dataset CSV file is in the parent directory.")
        return

    print(f"Loading dataset from: {dataset_path}")
    training_data = load_dataset_from_csv(dataset_path)
    print(f"Loaded {len(training_data)} reviews")
    print()

    # Count positive and negative samples
    positive_count = sum(1 for _, label in training_data if label == 'positive')
    negative_count = len(training_data) - positive_count
    print(f"Positive reviews: {positive_count}")
    print(f"Negative reviews: {negative_count}")
    print()

    # Split data for evaluation
    train_data, test_data = train_test_split(
        training_data,
        test_size=0.2,
        random_state=42,
        stratify=[label for _, label in training_data]
    )

    print(f"Training set size: {len(train_data)}")
    print(f"Test set size: {len(test_data)}")
    print()

    # Train the model
    print("Training sentiment model...")
    model = train_sentiment_model(train_data)
    print("Model trained successfully!")
    print()

    # Evaluate on test set
    print("Evaluating model on test set...")
    metrics = evaluate_model(model, test_data)
    print(f"Accuracy: {metrics['accuracy']:.4f}")
    print()
    print("Confusion Matrix:")
    print(metrics['confusion_matrix'])
    print()
    print("Classification Report:")
    print(metrics['classification_report'])
    print()

    # Test with example inputs as per problem statement
    print("=" * 80)
    print("Testing with example inputs:")
    print("=" * 80)
    print()

    test_cases = [
        "The seats were comfortable and service was great!",
        "They lost my baggage and were very unhelpful!",
        "Nothing special, just an average flight.",
        "I love this airline",
        "Worst experience ever",
        "The flight was on time, and the staff was friendly.",
        "I had to wait 3 hours due to a delay. Terrible!",
        "Great legroom and comfortable seats.",
        "Lost my luggage, extremely upset about this.",
        "Check-in was smooth, no issues at all."
    ]

    for test_text in test_cases:
        prediction, confidence = predict_with_confidence(model, test_text)
        print(f"Text: \"{test_text}\"")
        print(f"Prediction: {prediction} ({confidence*100:.1f}% confidence)")
        print()

    # Save the model
    model_path = "sentiment_model.pkl"
    with open(model_path, 'wb') as f:
        pickle.dump(model, f)
    print(f"Model saved to: {model_path}")
    print()

    # Offer interactive mode
    print("=" * 80)
    interactive = input("Enter interactive mode to test your own reviews? (y/n): ").strip().lower()
    if interactive == 'y':
        interactive_prediction_mode(model)


if __name__ == "__main__":
    main()

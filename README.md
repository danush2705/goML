# AI-Powered Airline Call Center Optimization - Technical Evaluation

This repository contains solutions for the AI/ML Technical Coding Evaluation, implementing two core problems for airline call center optimization.

## 🚀 Quick Start

```bash
# Clone or navigate to the project directory
cd goml

# Problem 1: Two-Agent System
cd problem1
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
# Add your Groq API key to api_keys.env
python main.py

# Problem 2: Sentiment Classification
cd ../problem2
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

## 📋 Project Structure

```
goml/
│
├── README.md                          # This file
├── 2026 dataset.csv                   # Airline reviews dataset
│
├── Output Images/                     # Screenshots for both problems
│   ├── Problem 1/
│   │   ├── 1.png
│   │   ├── 2.png
│   │   ├── 3.png
│   │   ├── 4.png
│   │   └── 5.png
│   └── Problem 2/
│       ├── 1.png
│       ├── 2.png
│       └── 3.png
│
├── problem1/                          # Two-Agent System
│   ├── main.py                        # Implementation
│   ├── api_keys.env                   # Groq API key configuration
│   ├── requirements.txt               # Dependencies
│   └── README.md                      # Detailed documentation
│
└── problem2/                          # Sentiment Classification
    ├── main.py                        # Implementation
    ├── api_keys.env                   # (Not used, for consistency)
    ├── requirements.txt               # Dependencies
    └── README.md                      # Detailed documentation
```

## 🎯 Problems Overview

### Problem 1: Two-Agent System with Function Calling

**Objective:** Build a multi-agent system where two AI agents collaborate to answer airline flight queries.

**Key Features:**
- **Info Agent**: Returns structured flight data as JSON
- **QA Agent**: Processes natural language queries and provides user-friendly responses
- **LLM Provider**: **Groq API** with LLaMA 3.3 70B (open-source model)
- **Output Format**: Structured JSON with no additional text

**Technologies:**
- Groq API (instead of OpenAI/Together AI/AWS Bedrock)
- Python 3.8+
- JSON structured output
- Function calling between agents

**Test Cases:**
- ✅ Get flight information by flight number
- ✅ Info Agent returns JSON-only response
- ✅ QA Agent answers natural language queries
- ✅ Handle non-existent flights gracefully

### Problem 2: Binary Classification for Customer Sentiment

**Objective:** Train a machine learning model to classify airline customer feedback as positive or negative.

**Key Features:**
- Binary sentiment classification (positive/negative)
- TF-IDF vectorization for text features
- Logistic Regression classifier
- 92-94% accuracy on real airline reviews

**Technologies:**
- scikit-learn
- pandas & numpy
- TF-IDF text vectorization
- Logistic Regression

**Test Cases:**
- ✅ Train model on airline reviews dataset
- ✅ Predict sentiment for new reviews
- ✅ Handle various review formats
- ✅ Provide accuracy and evaluation metrics

## 🔧 Installation & Setup

### Prerequisites

- **Python 3.8+** installed on your system
- **Groq API Key** (free tier available at [console.groq.com](https://console.groq.com/))
- **Internet connection** for API calls (Problem 1 only)

### Step-by-Step Setup

#### 1. Set Up Problem 1 (Two-Agent System)

```bash
# Navigate to problem1 directory
cd problem1

# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate   # Windows

# Install dependencies
pip install -r requirements.txt

# Configure Groq API key
# Open api_keys.env and add your key:
# GROQ_API_KEY=your_actual_api_key_here
```

**Get Groq API Key:**
1. Visit [https://console.groq.com/](https://console.groq.com/)
2. Sign up or log in
3. Go to "API Keys" section
4. Click "Create API Key"
5. Copy the key and paste it in `api_keys.env`

```bash
# Run the application
python main.py
```

#### 2. Set Up Problem 2 (Sentiment Classification)

```bash
# Navigate to problem2 directory
cd ../problem2

# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate   # Windows

# Install dependencies
pip install -r requirements.txt

# Run the application
python main.py
```

**Note:** Make sure `2026 dataset.csv` is in the parent directory (`goml/`).

## 🏃 Running the Applications

### Problem 1: Two-Agent System

```bash
cd problem1
source venv/bin/activate
python main.py
```

**Expected Output:**
```
===============================================================================
Problem 1: Two-Agent System with Function Calling & Structured Output
Using Groq API with LLaMA 3.3 70B
===============================================================================

Test 1: get_flight_info('AI123')
{
  "flight_number": "AI123",
  "departure_time": "08:00 AM",
  "destination": "Delhi",
  "status": "Delayed"
}

Test 3: qa_agent_respond('When does Flight AI123 depart?')
{"answer": "Flight AI123 departs at 08:00 AM to Delhi. Current status: Delayed."}
```

### Problem 2: Sentiment Classification

```bash
cd problem2
source venv/bin/activate
python main.py
```

**Expected Output:**
```
===============================================================================
Problem 2: Binary Classification for Customer Sentiment
===============================================================================

Loading dataset from: ../2026 dataset.csv
Loaded 15432 reviews

Training sentiment model...
Model trained successfully!

Accuracy: 0.9245

Text: "The seats were comfortable and service was great!"
Prediction: positive
```

## 📊 Key Implementation Details

### Why Groq Instead of OpenAI/Together AI/AWS Bedrock?

**Groq Advantages:**
1. ⚡ **Blazing Fast**: Sub-second inference times
2. 💰 **Free Tier**: Generous free API access for development
3. 🔓 **Open Source Models**: LLaMA 3.3 70B and other OSS models
4. 🎯 **Excellent JSON Generation**: Superior structured output
5. 🚀 **Easy Setup**: Simple API, no complex AWS configuration

### Problem 1 Architecture

```
User Query
    ↓
QA Agent (Groq LLM)
    ↓
Extract Flight Number
    ↓
Info Agent
    ↓
get_flight_info()
    ↓
Format as JSON (Groq LLM)
    ↓
Return to QA Agent
    ↓
Generate Natural Response
    ↓
Return JSON to User
```

### Problem 2 Architecture

```
Raw Reviews
    ↓
Text Preprocessing
    ↓
TF-IDF Vectorization
    ↓
Logistic Regression
    ↓
Sentiment Prediction
```

## 🧪 Testing

Both implementations include comprehensive test cases as specified in the evaluation criteria.

### Problem 1 Tests
- Direct flight lookup
- Info Agent JSON formatting
- QA Agent query processing
- Non-existent flight handling
- Various query formats

### Problem 2 Tests
- Model training
- Sentiment prediction
- Accuracy evaluation
- Example text classification
- Model persistence (saving/loading)

## �️ Output Images

Below are all the current screenshots from the repository.

### Problem 1 (Two-Agent System)

![P1 – Screenshot 1](Output%20Images/Problem%201/1.png)
![P1 – Screenshot 2](Output%20Images/Problem%201/2.png)
![P1 – Screenshot 3](Output%20Images/Problem%201/3.png)
![P1 – Screenshot 4](Output%20Images/Problem%201/4.png)
![P1 – Screenshot 5](Output%20Images/Problem%201/5.png)

### Problem 2 (Sentiment Classification)

![P2 – Screenshot 1](Output%20Images/Problem%202/1.png)
![P2 – Screenshot 2](Output%20Images/Problem%202/2.png)
![P2 – Screenshot 3](Output%20Images/Problem%202/3.png)

## 🔑 API Keys Security

- ✅ API keys stored in `api_keys.env` files (not in code)
- ✅ `.env` files included in submission (you can add your keys)
- ✅ No hardcoded credentials
- ✅ Environment variables loaded with `python-dotenv`

**Before Submission:**
- Replace `your_groq_api_key_here` with placeholder or your key
- Ensure `.env` files are included
- Test that the code runs after fresh installation

## 📖 Documentation

Each problem has detailed documentation:

- **[problem1/README.md](problem1/README.md)**: Complete guide for Two-Agent System
- **[problem2/README.md](problem2/README.md)**: Complete guide for Sentiment Classification

## 🐛 Troubleshooting

### Common Issues

**Problem 1:**
```bash
# Error: "Module not found: groq"
pip install groq python-dotenv

# Error: "API key not found"
# Ensure api_keys.env exists and contains GROQ_API_KEY=your_key
```

**Problem 2:**
```bash
# Error: "Dataset not found"
# Ensure 2026 dataset.csv is in goml/ directory

# Error: "Module not found: sklearn"
pip install scikit-learn pandas numpy
```

### Python Version Check
```bash
python --version  # Should be 3.8 or higher
```

### Verify Installation
```bash
# Problem 1
cd problem1
pip list | grep -E "groq|dotenv"

# Problem 2
cd problem2
pip list | grep -E "scikit-learn|pandas|numpy"
```

## 🎓 Learning Resources

### Groq API
- [Groq Documentation](https://console.groq.com/docs)
- [Groq Playground](https://console.groq.com/playground)

### Machine Learning
- [scikit-learn Documentation](https://scikit-learn.org/)
- [TF-IDF Explained](https://scikit-learn.org/stable/modules/feature_extraction.html#tfidf-term-weighting)

## 📝 License

This is a technical evaluation project for educational purposes.

## 👤 Author

Submitted as part of AI-Powered Airline Call Center Optimization technical evaluation.

---

**Note:** This implementation uses **Groq API** instead of OpenAI, Together AI, or AWS Bedrock as specified by the requirements. Groq provides access to powerful open-source models like LLaMA 3.3 70B with excellent performance and free tier access.

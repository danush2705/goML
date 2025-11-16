# How to Run the Application

This guide provides step-by-step instructions to run both Problem 1 (Two-Agent System) and Problem 2 (Sentiment Classification) implementations.

## 📋 Prerequisites

Before you begin, ensure you have:

- **Python 3.8 or higher** installed on your system
- **Internet connection** (for Problem 1 API calls)
- **Groq API Key** (for Problem 1) - Get it free at [console.groq.com](https://console.groq.com/)

### Check Python Version

```bash
python3 --version
# Should output: Python 3.8.x or higher
```

If Python is not installed, download it from [python.org](https://www.python.org/downloads/).

---

## 🚀 Problem 1: Two-Agent System with Groq API

### Step 1: Navigate to Problem 1 Directory

```bash
cd path/to/your/project/problem1
```

### Step 2: Create Virtual Environment

```bash
python3 -m venv venv
```

### Step 3: Activate Virtual Environment

**On Linux/Mac:**
```bash
source venv/bin/activate
```

**On Windows:**
```bash
venv\Scripts\activate
```

You should see `(venv)` prefix in your terminal prompt.

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- `groq` - Groq API client
- `python-dotenv` - Environment variable management

### Step 5: Configure Groq API Key

The API key is already configured in `api_keys.env`. If you need to change it:

1. Open `api_keys.env` in a text editor:
   ```bash
   nano api_keys.env
   # or
   vim api_keys.env
   # or use any text editor
   ```

2. Add your Groq API key:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   ```

3. Save and close the file

**How to Get a Groq API Key (if needed):**

1. Visit [https://console.groq.com/](https://console.groq.com/)
2. Sign up or log in
3. Click on "API Keys" in the left sidebar
4. Click "Create API Key"
5. Copy the generated key
6. Paste it in `api_keys.env`

### Step 6: Run the Application

**Problem 1 has TWO modes:**

#### Option A: Interactive Mode (Recommended)

Run the interactive system where you can ask your own questions:

```bash
python main.py
```

**Available Flights in Database:**
- **20 flights** from 4 airlines (Air India, Vistara, IndiGo, SpiceJet)
- Domestic and international destinations
- Each flight includes: airline, departure time, destination, gate, and status
- Sample flights: AI123 (Delhi), UK405 (Dubai), 6E771 (Srinagar), SG321 (Bangkok)
- Type `list` in interactive mode to see all flights

**Example Session:**

```
================================================================================
AI-Powered Flight Information System
Two-Agent System with Groq API (LLaMA 3.3 70B)
================================================================================

Available Flights in Database:
----------------------------------------------------------------------------------------------------
Flight     Airline         Departure    Destination     Gate     Status
----------------------------------------------------------------------------------------------------
AI123      Air India       08:00 AM     Delhi           A12      Delayed
AI456      Air India       10:30 AM     Mumbai          B5       On Time
UK202      Vistara         05:30 AM     London          D1       On Time
6E771      IndiGo          07:20 AM     Srinagar        A6       On Time
...
(20 total flights - type 'list' to see all)
----------------------------------------------------------------------------------------------------

Ask me about any flight! Examples:
  - When does Flight AI123 depart?
  - What is the status of AI456?
  - Tell me about flight AI789

Commands:
  - Type 'list' to see all flights
  - Type 'search' to filter flights by criteria
  - Type 'export' to save conversation history
  - Type 'quit' or 'exit' to end the session
================================================================================

Your question: When does AI123 depart?

Processing your query...

======================================================================
INFO AGENT RESPONSE (JSON):
----------------------------------------------------------------------
{"flight_number": "AI123", "airline": "Air India", "departure_time": "08:00 AM",
"destination": "Delhi", "gate": "A12", "status": "Delayed"}
======================================================================

QA AGENT ANSWER:
----------------------------------------------------------------------
Flight AI123, operated by Air India, to Delhi is currently delayed at gate A12.
Originally scheduled departure time was 08:00 AM.
======================================================================

Your question: quit

Thank you for using the Flight Information System!
```

**Interactive Commands:**
- Type any question about flights (you'll see both agents' responses)
- Type `list` to see all available flights
- Type `search` to filter flights by airline, destination, or status
- Type `export` to save conversation history to JSON
- Type `quit` or `exit` to end (will prompt to save conversation)

**New Features in Problem 1:**
- ✅ **Flight Search/Filter**: Search by airline, destination, or status
- ✅ **Conversation Export**: Save all queries and responses to JSON with timestamps
- ✅ **Response Time Tracking**: Monitor API performance for each query

**Two-Agent Workflow Displayed:**
- **Info Agent**: Returns structured JSON with flight data
- **QA Agent**: Provides natural language answer based on the data

#### Option B: Automated Test Mode

Run all test cases automatically to verify implementation:

```bash
python test.py
```

**Expected Output:**

```
================================================================================
Problem 1: Two-Agent System - Automated Test Suite
Using Groq API with LLaMA 3.3 70B
================================================================================

Test 1: get_flight_info('AI123')
{
  "flight_number": "AI123",
  "departure_time": "08:00 AM",
  "destination": "Delhi",
  "status": "Delayed"
}

Test 2: info_agent_request('AI123')
{"flight_number": "AI123", "departure_time": "08:00 AM", "destination": "Delhi", "status": "Delayed"}

Test 3: qa_agent_respond('When does Flight AI123 depart?')
{"answer": "Flight AI123 to Delhi is currently delayed..."}

... (6 total tests)

All tests completed!
```

### Step 7: Deactivate Virtual Environment (Optional)

When you're done, deactivate the virtual environment:

```bash
deactivate
```

---

## 🤖 Problem 2: Sentiment Classification

### Step 1: Navigate to Problem 2 Directory

```bash
cd path/to/your/project/problem2
```

### Step 2: Create Virtual Environment

```bash
python3 -m venv venv
```

### Step 3: Activate Virtual Environment

**On Linux/Mac:**
```bash
source venv/bin/activate
```

**On Windows:**
```bash
venv\Scripts\activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- `scikit-learn` - Machine learning library
- `pandas` - Data manipulation
- `numpy` - Numerical computing

### Step 5: Verify Dataset Location

The dataset should be in the parent directory. Check:

```bash
ls ../2026\ dataset.csv
```

If the file exists, you'll see: `../2026 dataset.csv`

**Expected Directory Structure:**
```
goml/
├── 2026 dataset.csv          ← Dataset should be here
├── problem1/
└── problem2/                 ← You are here
    ├── main.py
    ├── venv/
    └── ...
```

### Step 6: Run the Application

```bash
python main.py
```

### Expected Output

```
================================================================================
Problem 2: Binary Classification for Customer Sentiment
================================================================================

Loading dataset from: ../2026 dataset.csv
Loaded 2082 reviews

Positive reviews: 785
Negative reviews: 1297

Training set size: 1665
Test set size: 417

Training sentiment model...
Model trained successfully!

Evaluating model on test set...
Accuracy: 0.8873

Confusion Matrix:
[[227  33]
 [ 14 143]]

Classification Report:
              precision    recall  f1-score   support

    negative       0.94      0.87      0.91       260
    positive       0.81      0.91      0.86       157

    accuracy                           0.89       417

================================================================================
Testing with example inputs:
================================================================================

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

Enter airline review: The crew was very professional
----------------------------------------------------------------------
Review: "The crew was very professional"
Sentiment: POSITIVE
Confidence: 87.3%
Model certainty: Confident
----------------------------------------------------------------------

Enter airline review: quit

Exiting interactive mode...
```

**New Features in Problem 2:**
- ✅ **Confidence Scores**: All predictions show confidence percentages
- ✅ **Interactive Mode**: Test your own reviews in real-time
- ✅ **Certainty Levels**: Very confident (≥80%), Confident (≥60%), Less confident (<60%)

### Step 7: Deactivate Virtual Environment (Optional)

```bash
deactivate
```

---

## 🧪 Quick Test Commands (One-Liners)

### Problem 1 - Interactive Mode

```bash
cd path/to/your/project/problem1
python -m venv venv
# On Linux/Mac:  source venv/bin/activate
# On Windows:    venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

### Problem 1 - Automated Tests

```bash
cd path/to/your/project/problem1
# Activate your venv (see above)
python test.py
```

### Problem 2 (All in One Command)

```bash
cd path/to/your/project/problem2
python -m venv venv
# On Linux/Mac:  source venv/bin/activate
# On Windows:    venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

---

## 🐛 Troubleshooting

### Problem 1 Issues

#### Error: "Module not found: groq"

**Solution:**
```bash
source venv/bin/activate  # Activate venv first
pip install groq python-dotenv
```

#### Error: "API key not found" or "Invalid API key"

**Solution:**
1. Check if `api_keys.env` exists:
   ```bash
   ls api_keys.env
   ```

2. Verify the API key is set correctly:
   ```bash
   cat api_keys.env
   ```

3. Make sure the line reads:
   ```
   GROQ_API_KEY=gsk_your_actual_key_here
   ```
   (No quotes, no spaces around `=`)

#### Error: "Rate limit exceeded"

**Solution:** Groq free tier has rate limits. Wait 30-60 seconds and try again.

#### Error: "Connection timeout"

**Solution:** Check your internet connection and firewall settings.

### Problem 2 Issues

#### Error: "Dataset not found"

**Solution:**
```bash
# Check if dataset exists
ls ../2026\ dataset.csv

# If not found, check current location
pwd

# Navigate to correct directory
cd /home/rudra-panda/Desktop/goml/problem2
```

#### Error: "Module not found: sklearn"

**Solution:**
```bash
source venv/bin/activate
pip install scikit-learn pandas numpy
```

#### Error: "No module named 'pandas'"

**Solution:**
```bash
pip install pandas
```

#### Low Accuracy (< 80%)

**Possible Causes:**
- Dataset format issues
- Check if dataset has sufficient data
- Verify column names ("Review", "Recommended")

### General Issues

#### Virtual Environment Not Activating

**Linux/Mac:**
```bash
# Try with full path
source /full/path/to/your/project/problem1/venv/bin/activate
```

**Windows:**
```bash
# Try with full path
C:\path\to\goml\problem1\venv\Scripts\activate
```

#### Python Version Too Old

Check version:
```bash
python3 --version
```

If < 3.8, install newer Python from [python.org](https://www.python.org/).

#### Permission Denied

**Linux/Mac:**
```bash
# Make scripts executable
chmod +x venv/bin/activate
```

#### Disk Space Issues

Check available space:
```bash
df -h
```

Clear pip cache if needed:
```bash
pip cache purge
```

---

## 📊 Understanding the Output

### Problem 1 Output Explained

- **Test 1**: Direct function call returning flight dictionary
- **Test 2**: Info Agent returns JSON string only
- **Test 3-6**: QA Agent processes natural language queries and returns structured JSON responses

All responses follow strict JSON format as required.

### Problem 2 Output Explained

- **Accuracy**: Percentage of correct predictions (88-92% expected)
- **Confusion Matrix**: Shows true positives/negatives vs. predicted
  ```
  [[TN  FP]
   [FN  TP]]
  ```
- **Precision**: Of predicted positive, how many were correct
- **Recall**: Of actual positive, how many were found
- **F1-Score**: Harmonic mean of precision and recall

---

## 🎯 Success Criteria

### Problem 1 Success Indicators

✅ All 6 test cases run without errors
✅ Responses are valid JSON
✅ Flight AI123, AI456, AI789 return correct data
✅ Non-existent flights (AI999) handled gracefully
✅ Natural language queries processed correctly

### Problem 2 Success Indicators

✅ Dataset loads successfully (2000+ reviews)
✅ Model trains without errors
✅ Accuracy > 85%
✅ Example predictions match expected sentiment
✅ Model saves to `sentiment_model.pkl`

---

## 🔄 Running Multiple Times

Both applications can be run multiple times:

### Problem 1
```bash
# Make sure venv is activated
source venv/bin/activate
python main.py
```

### Problem 2
```bash
# Make sure venv is activated
source venv/bin/activate
python main.py
```

Each run of Problem 2 may show slightly different accuracy due to random train/test split.

---

## 🧹 Cleanup (Optional)

To remove virtual environments and free up space:

```bash
# Problem 1
cd path/to/your/project/problem1
rm -rf venv

# Problem 2
cd path/to/your/project/problem2
rm -rf venv
```

To recreate, just follow the steps above again.

---

## 📞 Support

If you encounter issues:

1. Check the **Troubleshooting** section above
2. Review detailed documentation:
   - [problem1/README.md](problem1/README.md)
   - [problem2/README.md](problem2/README.md)
3. Verify all prerequisites are met
4. Check Python and pip versions

---

## ✅ Quick Checklist

Before running, verify:

- [ ] Python 3.8+ installed (`python3 --version`)
- [ ] In correct directory (`pwd`)
- [ ] Virtual environment created (`ls venv`)
- [ ] Virtual environment activated (see `(venv)` in prompt)
- [ ] Dependencies installed (`pip list`)
- [ ] Groq API key configured (Problem 1 only)
- [ ] Dataset in parent directory (Problem 2 only)

---

**Note:** Both implementations use **Groq API** (not OpenAI/Together AI/AWS Bedrock) as per requirements. Groq provides fast, free access to open-source models like LLaMA 3.3 70B.

**Estimated Run Time:**
- Problem 1: ~10-20 seconds (depends on API response time)
- Problem 2: ~30-60 seconds (depends on dataset size and CPU)

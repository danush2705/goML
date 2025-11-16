# Problem 1: Two-Agent System with Function Calling & Structured Output

## Overview

This solution implements a two-agent system using **Groq API** with open-source LLM models (LLaMA 3.3 70B) for airline flight information queries. The system demonstrates:

- Multi-agent coordination between Info Agent and QA Agent
- Function calling between agents
- Structured JSON output generation
- Natural language query processing

## Available Flight Data

The system currently has **20 flights** in its database from multiple airlines:

### Airlines
- **Air India** (AI prefix) - 13 domestic flights
- **Vistara** (UK prefix) - 3 international flights
- **IndiGo** (6E prefix) - 3 domestic flights
- **SpiceJet** (SG prefix) - 1 international flight

### Sample Flights

| Flight | Airline | Departure | Destination | Gate | Status |
|--------|---------|-----------|-------------|------|---------|
| **AI123** | Air India | 08:00 AM | Delhi | A12 | Delayed |
| **AI456** | Air India | 10:30 AM | Mumbai | B5 | On Time |
| **AI789** | Air India | 02:15 PM | Bangalore | C8 | Cancelled |
| **UK202** | Vistara | 05:30 AM | London | D1 | On Time |
| **UK405** | Vistara | 01:00 PM | Dubai | D3 | Boarding |
| **6E771** | IndiGo | 07:20 AM | Srinagar | A6 | On Time |
| **SG321** | SpiceJet | 06:10 PM | Bangkok | D5 | On Time |

Type `list` in the interactive mode to see all 20 flights!

**Flight Information Includes:**
- Flight Number
- Airline Name
- Departure Time
- Destination
- Gate Number
- Flight Status (On Time, Delayed, Boarding, Cancelled)

You can query any of these flights using natural language questions!

## Architecture

### 1. Info Agent
- Has access to `get_flight_info(flight_number)` function
- Returns flight data as JSON only (no additional text)
- Uses Groq API to ensure proper JSON formatting

### 2. QA Agent
- Receives natural language queries from users
- Extracts flight numbers using Groq's LLM
- Calls Info Agent to fetch flight data
- Returns user-friendly structured JSON responses

## Prerequisites

- Python 3.8 or higher
- Groq API key (free tier available)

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

### Step 3: Get Groq API Key

1. Visit [Groq Console](https://console.groq.com/)
2. Sign up or log in to your account
3. Navigate to **API Keys** section
4. Click **Create API Key**
5. Copy the generated API key

### Step 4: Configure API Key

Open the `api_keys.env` file and add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key_here
```

**Important:** Replace `your_groq_api_key_here` with your actual API key.

## Usage

The application can be run in two modes:

### Mode 1: Interactive Mode (main.py) - Recommended

Run the interactive flight information system where you can ask questions:

```bash
python main.py
```

This starts an interactive session where you can:
- Ask questions about flights in natural language
- See **both agent responses**: Info Agent's JSON and QA Agent's natural language answer
- Type `list` to see all available flights
- Type `search` to filter flights by airline, destination, or status
- Type `export` to save conversation history to JSON
- Type `quit` or `exit` to end the session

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
AI789      Air India       02:15 PM     Bangalore       C8       Cancelled
...
(17 more flights - type 'list' to see all)
----------------------------------------------------------------------------------------------------

Ask me about any flight! Examples:
  - When does Flight AI123 depart?
  - What is the status of AI456?
  - Tell me about flight AI789
  - Is AI123 on time?

Type 'list' to see available flights
Type 'quit' or 'exit' to end the session
================================================================================

Your question: When does AI123 depart?

Processing your query...

======================================================================
INFO AGENT RESPONSE (JSON):
----------------------------------------------------------------------
{"flight_number": "AI123", "airline": "Air India", "departure_time": "08:00 AM", "destination": "Delhi", "gate": "A12", "status": "Delayed"}
======================================================================

QA AGENT ANSWER:
----------------------------------------------------------------------
Flight AI123, operated by Air India, to Delhi is currently delayed at gate A12. Originally scheduled departure time was 08:00 AM.
======================================================================

Your question: Tell me about UK405

Processing your query...

======================================================================
INFO AGENT RESPONSE (JSON):
----------------------------------------------------------------------
{"flight_number": "UK405", "airline": "Vistara", "departure_time": "01:00 PM", "destination": "Dubai", "gate": "D3", "status": "Boarding"}
======================================================================

QA AGENT ANSWER:
----------------------------------------------------------------------
Flight UK405, operated by Vistara, is currently boarding at gate D3 and is scheduled to depart at 1:00 PM for Dubai.
======================================================================

Your question: quit

Thank you for using the Flight Information System!
```

**Additional Features:**

1. **Flight Search/Filter** (`search` command):
   - Filter flights by airline (e.g., "Air India", "Vistara")
   - Filter by destination (e.g., "Delhi", "Mumbai")
   - Filter by status (e.g., "On Time", "Delayed", "Boarding")
   - Combine multiple filters for precise results
   - Press Enter to skip any filter criteria

2. **Conversation Export** (`export` command):
   - Saves entire conversation history to JSON file
   - Includes timestamps, queries, responses, and response times
   - Exports to `conversation_history.json` by default
   - Can also save on exit when prompted

3. **Response Time Tracking**:
   - Every query shows response time (⏱️ Response time: X.XXs)
   - Helps monitor API performance

**Two-Agent Workflow Displayed:**
- **Info Agent**: Returns structured JSON with flight data
- **QA Agent**: Provides natural language answer based on the data

### Mode 2: Automated Test Mode (test.py)

Run all automated test cases to verify the implementation:

```bash
python test.py
```

This runs 6 predefined test cases automatically and displays the results.

**Example Output:**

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
{"answer": "Flight AI123 departs at 08:00 AM to Delhi. Current status: Delayed."}
Answer: Flight AI123 departs at 08:00 AM to Delhi. Current status: Delayed.

Test 4: qa_agent_respond('What is the status of Flight AI999?')
{"answer": "Flight AI999 not found in database."}
Answer: Flight AI999 not found in database.

... (more tests)

All tests completed!
```

## Functions Implemented

### 1. `get_flight_info(flight_number: str) -> dict`

Simulates flight data retrieval from a mock database.

**Parameters:**
- `flight_number`: Flight number (e.g., "AI123")

**Returns:**
- Dictionary with flight information or `None` if not found

**Example:**
```python
result = get_flight_info("AI123")
# Returns: {"flight_number": "AI123", "departure_time": "08:00 AM", ...}
```

### 2. `info_agent_request(flight_number: str) -> str`

Info Agent function that returns flight data as JSON string.

**Parameters:**
- `flight_number`: Flight number to query

**Returns:**
- JSON string (no additional text)

**Example:**
```python
result = info_agent_request("AI123")
# Returns: '{"flight_number": "AI123", "departure_time": "08:00 AM", ...}'
```

### 3. `qa_agent_respond(user_query: str) -> str`

QA Agent function that processes natural language queries.

**Parameters:**
- `user_query`: Natural language question about a flight

**Returns:**
- JSON string with "answer" key containing the response

**Example:**
```python
result = qa_agent_respond("When does Flight AI123 depart?")
# Returns: '{"answer": "Flight AI123 departs at 08:00 AM to Delhi..."}'
```

### 4. `search_flights(airline=None, destination=None, status=None) -> List[dict]`

Search and filter flights by multiple criteria.

**Parameters:**
- `airline`: Filter by airline name (optional)
- `destination`: Filter by destination (optional)
- `status`: Filter by status (optional)

**Returns:**
- List of flight dictionaries matching all provided criteria

**Example:**
```python
# Find all delayed flights
results = search_flights(status="Delayed")

# Find all Air India flights to Delhi
results = search_flights(airline="Air India", destination="Delhi")
```

### 5. `export_conversation(conversation_history: List[dict], filename: str) -> None`

Export conversation history to a JSON file.

**Parameters:**
- `conversation_history`: List of conversation entries
- `filename`: Output filename (default: "conversation_history.json")

**Returns:**
- None (writes to file)

**Example:**
```python
export_conversation(conversation_history)
# Creates: conversation_history.json with timestamps and metrics
```

## Test Cases

The automated test suite (`test.py`) includes comprehensive test cases:

1. Direct function call to `get_flight_info`
2. Info Agent request for existing flight (returns JSON only)
3. QA Agent query for departure time
4. QA Agent query for non-existent flight (AI999)
5. Various natural language query formats
6. Status queries for different flights

## Output Images

Below are the screenshots for Problem 1 (Two-Agent System):

![P1 – Screenshot 1](../Output%20Images/Problem%201/1.png)
![P1 – Screenshot 2](../Output%20Images/Problem%201/2.png)
![P1 – Screenshot 3](../Output%20Images/Problem%201/3.png)
![P1 – Screenshot 4](../Output%20Images/Problem%201/4.png)
![P1 – Screenshot 5](../Output%20Images/Problem%201/5.png)

## Why Groq?

Groq provides:
- **Fast inference**: Sub-second response times
- **Free tier**: Generous free API access
- **Open-source models**: Access to LLaMA 3.3 70B and other models
- **High quality**: Excellent JSON generation and instruction following

## Troubleshooting

### Issue: "Module not found: groq"
**Solution:** Make sure you've activated the virtual environment and run `pip install -r requirements.txt`

### Issue: "API key not found"
**Solution:** Ensure `api_keys.env` file exists and contains your valid Groq API key

### Issue: "Rate limit exceeded"
**Solution:** Groq free tier has rate limits. Wait a moment and try again, or upgrade your plan.

### Issue: Import errors
**Solution:** Ensure you're using Python 3.8+ and all dependencies are installed:
```bash
python --version
pip install --upgrade -r requirements.txt
```

## Design Decisions

1. **Groq over OpenAI/Together AI**: Groq offers faster inference and excellent free tier
2. **LLaMA 3.3 70B**: Balanced performance and quality for JSON generation
3. **Pipeline approach**: Modular design allows easy testing and modification
4. **Fallback mechanisms**: Direct JSON conversion if LLM formatting fails
5. **Regex backup**: Uses regex for flight number extraction as fallback

## Future Enhancements

- Add real database integration
- Implement caching for repeated queries
- Add support for multi-leg flights
- Extend to handle booking and cancellations
- Add conversation history/context

## License

This is a coding evaluation project for educational purposes.

"""
Problem 1: Two-Agent System with Function Calling & Structured Output
Using Groq API for LLM interactions
"""

import json
import os
import re
from typing import Dict
from groq import Groq
from dotenv import load_dotenv

# Load environment variables
load_dotenv('api_keys.env')

# Initialize Groq client
client = Groq(api_key=os.getenv('GROQ_API_KEY'))

# Mock flight database
FLIGHT_DATABASE = {
    "AI123": {
        "flight_number": "AI123",
        "airline": "Air India",
        "departure_time": "08:00 AM",
        "destination": "Delhi",
        "gate": "A12",
        "status": "Delayed"
    },
    "AI456": {
        "flight_number": "AI456",
        "airline": "Air India",
        "departure_time": "10:30 AM",
        "destination": "Mumbai",
        "gate": "B5",
        "status": "On Time"
    },
    "AI789": {
        "flight_number": "AI789",
        "airline": "Air India",
        "departure_time": "02:15 PM",
        "destination": "Bangalore",
        "gate": "C8",
        "status": "Cancelled"
    },
    "AI234": {
        "flight_number": "AI234",
        "airline": "Air India",
        "departure_time": "06:45 AM",
        "destination": "Chennai",
        "gate": "A7",
        "status": "On Time"
    },
    "AI567": {
        "flight_number": "AI567",
        "airline": "Air India",
        "departure_time": "09:15 AM",
        "destination": "Kolkata",
        "gate": "B12",
        "status": "Boarding"
    },
    "AI890": {
        "flight_number": "AI890",
        "airline": "Air India",
        "departure_time": "11:00 AM",
        "destination": "Hyderabad",
        "gate": "A3",
        "status": "On Time"
    },
    "AI345": {
        "flight_number": "AI345",
        "airline": "Air India",
        "departure_time": "01:30 PM",
        "destination": "Pune",
        "gate": "C2",
        "status": "Delayed"
    },
    "AI678": {
        "flight_number": "AI678",
        "airline": "Air India",
        "departure_time": "03:45 PM",
        "destination": "Ahmedabad",
        "gate": "B8",
        "status": "On Time"
    },
    "AI901": {
        "flight_number": "AI901",
        "airline": "Air India",
        "departure_time": "05:20 PM",
        "destination": "Jaipur",
        "gate": "A15",
        "status": "On Time"
    },
    "AI112": {
        "flight_number": "AI112",
        "airline": "Air India",
        "departure_time": "07:00 PM",
        "destination": "Goa",
        "gate": "C5",
        "status": "Boarding"
    },
    "AI224": {
        "flight_number": "AI224",
        "airline": "Air India",
        "departure_time": "08:30 PM",
        "destination": "Kochi",
        "gate": "B3",
        "status": "On Time"
    },
    "AI335": {
        "flight_number": "AI335",
        "airline": "Air India",
        "departure_time": "10:15 PM",
        "destination": "Lucknow",
        "gate": "A9",
        "status": "Delayed"
    },
    "AI447": {
        "flight_number": "AI447",
        "airline": "Air India",
        "departure_time": "11:45 PM",
        "destination": "Indore",
        "gate": "C11",
        "status": "On Time"
    },
    "UK202": {
        "flight_number": "UK202",
        "airline": "Vistara",
        "departure_time": "05:30 AM",
        "destination": "London",
        "gate": "D1",
        "status": "On Time"
    },
    "UK405": {
        "flight_number": "UK405",
        "airline": "Vistara",
        "departure_time": "01:00 PM",
        "destination": "Dubai",
        "gate": "D3",
        "status": "Boarding"
    },
    "UK608": {
        "flight_number": "UK608",
        "airline": "Vistara",
        "departure_time": "09:30 PM",
        "destination": "Singapore",
        "gate": "D7",
        "status": "On Time"
    },
    "6E771": {
        "flight_number": "6E771",
        "airline": "IndiGo",
        "departure_time": "07:20 AM",
        "destination": "Srinagar",
        "gate": "A6",
        "status": "On Time"
    },
    "6E882": {
        "flight_number": "6E882",
        "airline": "IndiGo",
        "departure_time": "12:40 PM",
        "destination": "Varanasi",
        "gate": "B10",
        "status": "On Time"
    },
    "6E993": {
        "flight_number": "6E993",
        "airline": "IndiGo",
        "departure_time": "04:55 PM",
        "destination": "Bhubaneswar",
        "gate": "C9",
        "status": "Delayed"
    },
    "SG321": {
        "flight_number": "SG321",
        "airline": "SpiceJet",
        "departure_time": "06:10 PM",
        "destination": "Bangkok",
        "gate": "D5",
        "status": "On Time"
    }
}


def get_flight_info(flight_number: str) -> dict:
    """
    Simulates flight data retrieval.

    Args:
        flight_number: The flight number to look up (e.g., "AI123")

    Returns:
        A dictionary with flight information containing:
        - flight_number: str
        - departure_time: str
        - destination: str
        - status: str

        Returns None if flight not found.
    """
    return FLIGHT_DATABASE.get(flight_number.upper())


def info_agent_request(flight_number: str) -> str:
    """
    Info Agent: Calls get_flight_info and returns data as a JSON string.
    Uses Groq API to format the response properly.

    Args:
        flight_number: The flight number to query

    Returns:
        A JSON string containing the flight information (no extra text)
    """
    flight_data = get_flight_info(flight_number)

    if flight_data is None:
        return json.dumps({"error": "Flight not found"})

    # Use Groq to ensure proper JSON formatting
    prompt = f"""You are an Info Agent that returns ONLY valid JSON data, with no additional text.
Given the following flight information, return it as a properly formatted JSON string:

Flight Number: {flight_data['flight_number']}
Airline: {flight_data['airline']}
Departure Time: {flight_data['departure_time']}
Destination: {flight_data['destination']}
Gate: {flight_data['gate']}
Status: {flight_data['status']}

Return ONLY the JSON object with these exact keys: flight_number, airline, departure_time, destination, gate, status.
Do not include any explanatory text, markdown formatting, or code blocks. Just the raw JSON."""

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",  # Groq's powerful open-source model
            messages=[
                {"role": "system", "content": "You are a data formatting agent. Return only valid JSON with no additional text."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.1,
            max_tokens=200
        )

        result = response.choices[0].message.content.strip()

        # Clean up any potential markdown code blocks
        if result.startswith('```'):
            result = re.sub(r'```json\s*|\s*```', '', result).strip()

        # Validate it's proper JSON
        json.loads(result)
        return result

    except Exception as e:
        # Fallback to direct JSON conversion
        return json.dumps(flight_data)


def qa_agent_respond(user_query: str) -> str:
    """
    QA Agent: Receives user queries, calls Info Agent, and returns structured JSON.
    Uses Groq API to understand the query and format the response.

    Args:
        user_query: Natural language query about a flight

    Returns:
        A JSON string with an "answer" key containing the response
    """
    # Use Groq to extract flight number from query
    extraction_prompt = f"""Extract the flight number from this query: "{user_query}"

Return ONLY the flight number (e.g., AI123) with no other text.
If no flight number is found, return "NONE"."""

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "You extract flight numbers from text. Return only the flight number."},
                {"role": "user", "content": extraction_prompt}
            ],
            temperature=0.1,
            max_tokens=50
        )

        flight_number = response.choices[0].message.content.strip()

        # Also try regex as backup
        regex_match = re.search(r'\b([A-Z]{2}\d{3,4})\b', user_query, re.IGNORECASE)
        if regex_match and flight_number == "NONE":
            flight_number = regex_match.group(1)

        if flight_number == "NONE" or not flight_number:
            return json.dumps({"answer": "Could not identify a flight number in your query."})

        # Call Info Agent
        flight_info_json = info_agent_request(flight_number)
        flight_info = json.loads(flight_info_json)

        # Check if flight was found
        if "error" in flight_info:
            return json.dumps({"answer": f"Flight {flight_number.upper()} not found in database."})

        # Use Groq to generate a natural language response
        answer_prompt = f"""Given this flight information:
{json.dumps(flight_info, indent=2)}

And this user query: "{user_query}"

Generate a concise, natural language answer that includes the relevant flight details.
Keep it under 2 sentences."""

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "You are a helpful airline assistant. Provide concise answers."},
                {"role": "user", "content": answer_prompt}
            ],
            temperature=0.3,
            max_tokens=150
        )

        answer = response.choices[0].message.content.strip()

        return json.dumps({"answer": answer})

    except Exception as e:
        return json.dumps({"answer": f"Error processing query: {str(e)}"})


def search_flights(airline=None, destination=None, status=None):
    """
    Search and filter flights by criteria.

    Args:
        airline: Filter by airline name (e.g., "Air India", "Vistara")
        destination: Filter by destination (e.g., "Delhi", "Mumbai")
        status: Filter by status (e.g., "On Time", "Delayed", "Boarding")

    Returns:
        List of matching flight dictionaries
    """
    results = []

    for flight_num, info in FLIGHT_DATABASE.items():
        # Check if flight matches all provided criteria
        match = True

        if airline and airline.lower() not in info['airline'].lower():
            match = False
        if destination and destination.lower() not in info['destination'].lower():
            match = False
        if status and status.lower() not in info['status'].lower():
            match = False

        if match:
            results.append({**info, 'flight_number': flight_num})

    return results


def display_search_results(results):
    """Display search results in a formatted table"""
    if not results:
        print("\nNo flights found matching your criteria.")
        return

    print(f"\nFound {len(results)} flight(s):")
    print("-" * 100)
    print(f"{'Flight':<10} {'Airline':<15} {'Departure':<12} {'Destination':<15} {'Gate':<8} {'Status':<12}")
    print("-" * 100)
    for flight in results:
        print(f"{flight['flight_number']:<10} {flight['airline']:<15} {flight['departure_time']:<12} {flight['destination']:<15} {flight['gate']:<8} {flight['status']:<12}")
    print("-" * 100)
    print()


def display_available_flights():
    """Display available flights in the database"""
    print("\nAvailable Flights in Database:")
    print("-" * 100)
    print(f"{'Flight':<10} {'Airline':<15} {'Departure':<12} {'Destination':<15} {'Gate':<8} {'Status':<12}")
    print("-" * 100)
    for flight_num, info in FLIGHT_DATABASE.items():
        print(f"{flight_num:<10} {info['airline']:<15} {info['departure_time']:<12} {info['destination']:<15} {info['gate']:<8} {info['status']:<12}")
    print("-" * 100)
    print()


def export_conversation(conversation_history, filename="conversation_history.json"):
    """
    Export conversation history to JSON file.

    Args:
        conversation_history: List of conversation entries
        filename: Output filename (default: conversation_history.json)
    """
    import datetime

    export_data = {
        "export_date": datetime.datetime.now().isoformat(),
        "total_queries": len(conversation_history),
        "conversation": conversation_history
    }

    with open(filename, 'w') as f:
        json.dump(export_data, f, indent=2)

    print(f"\n✓ Conversation exported to: {filename}")
    print(f"✓ Total queries saved: {len(conversation_history)}\n")


def main():
    """Interactive mode - Ask questions about flights"""
    # Initialize conversation history
    conversation_history = []

    print("=" * 80)
    print("AI-Powered Flight Information System")
    print("Two-Agent System with Groq API (LLaMA 3.3 70B)")
    print("=" * 80)

    display_available_flights()

    print("Ask me about any flight! Examples:")
    print("  - When does Flight AI123 depart?")
    print("  - What is the status of AI456?")
    print("  - Tell me about flight AI789")
    print("  - Is AI123 on time?")
    print()
    print("Commands:")
    print("  - Type 'list' to see all flights")
    print("  - Type 'search' to filter flights by criteria")
    print("  - Type 'export' to save conversation history")
    print("  - Type 'quit' or 'exit' to end the session")
    print("=" * 80)
    print()

    while True:
        try:
            # Get user input
            user_query = input("Your question: ").strip()

            # Check for exit commands
            if user_query.lower() in ['quit', 'exit', 'q']:
                print("\nThank you for using the Flight Information System!")
                if conversation_history:
                    save = input("Save conversation history before exiting? (y/n): ").strip().lower()
                    if save == 'y':
                        export_conversation(conversation_history)
                break

            # Check for list command
            if user_query.lower() == 'list':
                display_available_flights()
                continue

            # Check for export command
            if user_query.lower() == 'export':
                if conversation_history:
                    export_conversation(conversation_history)
                else:
                    print("\nNo conversation history to export yet.\n")
                continue

            # Check for search command
            if user_query.lower() == 'search':
                print("\n--- Flight Search ---")
                airline = input("Filter by airline (or press Enter to skip): ").strip()
                destination = input("Filter by destination (or press Enter to skip): ").strip()
                status = input("Filter by status (or press Enter to skip): ").strip()

                results = search_flights(
                    airline=airline if airline else None,
                    destination=destination if destination else None,
                    status=status if status else None
                )
                display_search_results(results)
                continue

            # Skip empty queries
            if not user_query:
                continue

            # Process the query
            print("\nProcessing your query...\n")
            import time
            start_time = time.time()

            # Extract flight number to show both agent responses
            import re
            flight_match = re.search(r'\b([A-Z]{2}\d{3,4})\b', user_query, re.IGNORECASE)

            info_response = None
            if flight_match:
                flight_number = flight_match.group(1).upper()

                # Show Info Agent response (raw JSON)
                print("=" * 70)
                print("INFO AGENT RESPONSE (JSON):")
                print("-" * 70)
                info_response = info_agent_request(flight_number)
                print(info_response)
                print("=" * 70)
                print()

            # Show QA Agent response (natural language)
            print("QA AGENT ANSWER:")
            print("-" * 70)
            result = qa_agent_respond(user_query)

            # Parse and display the response
            answer_text = ""
            try:
                parsed = json.loads(result)
                answer_text = parsed['answer']
                print(f"{answer_text}")
            except json.JSONDecodeError:
                answer_text = result
                print(f"{result}")
            print("=" * 70)

            # Show response time
            elapsed_time = time.time() - start_time
            print(f"⏱️  Response time: {elapsed_time:.2f}s")
            print()

            # Record conversation
            conversation_entry = {
                "query": user_query,
                "info_agent_response": info_response,
                "qa_agent_response": result,
                "answer": answer_text,
                "response_time": f"{elapsed_time:.2f}s"
            }
            conversation_history.append(conversation_entry)

        except KeyboardInterrupt:
            print("\n\nSession interrupted. Goodbye!")
            break
        except Exception as e:
            print(f"\nError: {str(e)}")
            print("Please try again.\n")


if __name__ == "__main__":
    main()

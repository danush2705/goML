"""
Problem 1: Two-Agent System - Automated Test Suite
Runs all test cases automatically to verify implementation
"""

import json
from main import get_flight_info, info_agent_request, qa_agent_respond


def run_tests():
    """Run all automated test cases"""
    print("=" * 80)
    print("Problem 1: Two-Agent System - Automated Test Suite")
    print("Using Groq API with LLaMA 3.3 70B")
    print("=" * 80)
    print()

    # Test Case 1: get_flight_info
    print("Test 1: get_flight_info('AI123')")
    result = get_flight_info("AI123")
    print(json.dumps(result, indent=2))
    print()

    # Test Case 2: info_agent_request
    print("Test 2: info_agent_request('AI123')")
    result = info_agent_request("AI123")
    print(result)
    print()

    # Test Case 3: qa_agent_respond - valid flight
    print("Test 3: qa_agent_respond('When does Flight AI123 depart?')")
    result = qa_agent_respond("When does Flight AI123 depart?")
    print(result)
    parsed = json.loads(result)
    print(f"Answer: {parsed['answer']}")
    print()

    # Test Case 4: qa_agent_respond - non-existent flight
    print("Test 4: qa_agent_respond('What is the status of Flight AI999?')")
    result = qa_agent_respond("What is the status of Flight AI999?")
    print(result)
    parsed = json.loads(result)
    print(f"Answer: {parsed['answer']}")
    print()

    # Test Case 5: Different query format
    print("Test 5: qa_agent_respond('Tell me about AI456')")
    result = qa_agent_respond("Tell me about AI456")
    print(result)
    parsed = json.loads(result)
    print(f"Answer: {parsed['answer']}")
    print()

    # Test Case 6: Status query
    print("Test 6: qa_agent_respond('Is AI789 on time?')")
    result = qa_agent_respond("Is AI789 on time?")
    print(result)
    parsed = json.loads(result)
    print(f"Answer: {parsed['answer']}")
    print()

    print("=" * 80)
    print("All tests completed!")
    print("=" * 80)


if __name__ == "__main__":
    run_tests()

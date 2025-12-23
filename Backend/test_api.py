import requests

# Test health check
try:
    response = requests.get("http://localhost:8000/health")
    print("Health Check:", response.json())
except Exception as e:
    print("Error connecting to the server. Make sure the backend is running.")
    print(f"Error: {e}")
    exit(1)

# Test evaluation
test_data = {
    "problem": "Implement a function that adds two numbers",
    "solution": "def add(a, b):\n    return a + b"
}

try:
    response = requests.post("http://localhost:8000/evaluate", json=test_data)
    print("\nEvaluation Result:", response.json())
except Exception as e:
    print("\nError during evaluation:", e)
    print("Make sure the backend server is running and the endpoint is correct.")

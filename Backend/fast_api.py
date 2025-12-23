cd /Users/roshanisinghal/Downloads/JudgePro/Backend
cat > test_api.py << 'EOL'
import requests

# Test health check
response = requests.get("http://localhost:8000/health")
print("Health Check:", response.json())

# Test evaluation
test_data = {
    "problem": "Implement a function that adds two numbers",
    "solution": "def add(a, b):\n    return a + b"
}
response = requests.post("http://localhost:8000/evaluate", json=test_data)
print("Evaluation Result:", response.json())
EOL
import requests
import json

def run_test():
    url = "http://localhost:8000/predict"
    try:
        with open("tests/sample_request.json", "r") as f:
            data = json.load(f)
        
        response = requests.post(url, json=data)
        print(f"Status Code: {response.status_code}")
        print(f"Result: {response.json()}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    run_test()
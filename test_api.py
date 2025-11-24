import requests
import json

def test_compare():
    url = "http://127.0.0.1:8000/compare"
    headers = {"Content-Type": "application/json"}
    data = {
        "doc1": "The quick brown fox jumps over the lazy dog.",
        "doc2": "The quick brown fox jumps over the sleeping dog."
    }
    
    try:
        response = requests.post(url, headers=headers, json=data)
        print(f"Status Code: {response.status_code}")
        if response.status_code == 200:
            print("Response:")
            print(json.dumps(response.json(), indent=2))
        else:
            print("Error Response:")
            print(response.text)
    except requests.exceptions.ConnectionError:
        print("Could not connect to the server. Is it running?")

if __name__ == "__main__":
    test_compare()

import requests
import json

def test_login():
    url_direct = "http://localhost:8001/login"
    url_proxy = "http://localhost:8085/api/login"
    
    payload = {
        "email": "admin@pylearn.com",
        "password": "admin123"
    }
    
    headers = {
        "Content-Type": "application/json"
    }
    
    print("Testing direct backend (8001)...")
    try:
        r = requests.post(url_direct, json=payload, headers=headers)
        print(f"Status: {r.status_code}")
        print(f"Response: {r.text}")
    except Exception as e:
        print(f"Error: {e}")
        
    print("\nTesting proxy (8085)...")
    try:
        r = requests.post(url_proxy, json=payload, headers=headers)
        print(f"Status: {r.status_code}")
        print(f"Response: {r.text}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_login()

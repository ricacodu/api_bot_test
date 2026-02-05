import requests

url = 'http://127.0.0.1:3000/track_parcel'
data = {
    "conversation": {
        "memory": {
            "parcel-number": {
                "raw": "1Z12345E6605272234" 
            }
        }
    }
}

try:
    response = requests.post(url, json=data)
    print(f"Status Code: {response.status_code}")
    print("Response Body:")
    print(response.json())
except Exception as e:
    print(f"An error occurred: {e}")

import urllib.request
import json

url = "https://jsonplaceholder.typicode.com/users/1"

try:
    with urllib.request.urlopen(url, timeout=10) as response:
        data = json.loads(response.read())
        print("Status Code:", response.status)
        print(json.dumps(data, indent=4))
except Exception as e:
    print("API Error:", e)

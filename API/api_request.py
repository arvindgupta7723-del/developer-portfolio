import requests
import json

url = "https://jsonplaceholder.typicode.com/users/1"

response = requests.get(url)

if response.status_code == 200:
    data = response.json()

    print("API Response:")
    print(json.dumps(data, indent=4))

    with open("response.json", "w") as file:
        json.dump(data, file, indent=4)

    print("JSON file saved successfully!")
else:
    print("API request failed:", response.status_code)

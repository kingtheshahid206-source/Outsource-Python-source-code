import json
import requests
url = "https://jsonplaceholder.typicode.com/users"
response = requests.get(url)
if response.status_code == 200:
    data = response.json()
    for user in data:
        print(f"Name: {user['name']}")
        print(f"Email: {user['email']}")
        print(f"Phone: {user['phone']}")
    with open('users.json', 'w') as file:
        json.dump(data, file)
        print(f"Total number of users fetched: {len(data)}")
else:
    print("Failed to fetch user data")
import requests
#free fake api
url= "https://jsonplaceholder.typicode.com/users/1"

response = requests.get(url)
data = response.json()

print(f"Name: {data['name']}")
print(f"mail: {data['email']}")
print(f"city: {data['address']['city']}")
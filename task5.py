import requests

username = "PiyushCodess"  
url = f"https://api.github.com/users/{username}"

response = requests.get(url)
print(response.json())

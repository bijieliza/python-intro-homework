import requests
url="https://api.agify.io/?name=michael"
response=requests.get(url) 
data = response.json()
print("Name:", data["name"])
print("Predicted age:", data["age"])
birthday = data.get("birthday")
if birthday==None:
    print("Birthday: Not available")

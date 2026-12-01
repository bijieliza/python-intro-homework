
import os
import requests
API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")

# Stop if no API key is found
if not API_KEY:
    print("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
    exit()

# API URL

url = "https://api.restcountries.com/countries/v5/region/Europe?response_fields=names.common,population"
# Authorization header
headers = {
    "Authorization": f"Bearer {API_KEY}"
}
# Make API request
response = requests.get(url, headers=headers)

# Check for successful response
response.raise_for_status()

# Convert JSON response to Python dictionary

countries = response.json()["data"]["objects"]

for country in countries[:10]:
    print(country["names"]["common"])



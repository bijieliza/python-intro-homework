import requests
import sys
import os



# API URL
URL = "https://api.restcountries.com/countries/v5?response_fields=names.common,capitals,region,population"



# Convert JSON response to Python dictionary


def fetch_countries():
    """Fetch country data from the API and return a list of dictionaries."""
    try:
       # Get API key from environment variable
        API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")

# Stop if no API key is found
        if not API_KEY:
            print("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
            exit()
        # Authorization header
        headers = {
        "Authorization": f"Bearer {API_KEY}"
}

# Make API request
        response = requests.get(URL, headers=headers)

# Check for successful response
        response.raise_for_status()

        data = response.json()

    except requests.exceptions.RequestException as e:
        print(f"Error fetching country data: {e}")
        sys.exit()

    countries = []

    for country in data["data"]["objects"]:
        # Extract country name
        name = country.get("names", {}).get("common", "N/A")

        # Extract capital (first capital if present)
        capitals = country.get("capitals", [])
        if capitals and isinstance(capitals, list):
            capital = capitals[0].get("name", "N/A")
        else:
            capital = "N/A"

        region = country.get("region", "N/A")
        population = country.get("population", 0)

        countries.append({
            "name": name,
            "capital": capital,
            "region": region,
            "population": population
        })

    return countries


def search_by_name(countries):
    """Search countries by partial name match."""
    search_term = input("Search: ").strip().lower()

    matches = [
        country
        for country in countries      
        if search_term in country["name"].lower()

    ]

    if not matches:
        print("No matching countries found.")
        return

    print()

    for country in matches:
        print(
            f"{country['name']} — "
            f"Capital: {country['capital']} | "
            f"Region: {country['region']} | "
            f"Population: {country['population']:,}"
        )


def filter_by_region(countries):
    """Display countries in a region sorted by population."""
    region_name = input("Region: ").strip().lower()

    matches = [
        country
        for country in countries
        if country["region"].lower() == region_name
    ]

    if not matches:
        print("No countries found in that region.")
        return

    matches.sort(key=lambda c: c["population"], reverse=True)

    print()

    for country in matches:
        print(
            f"{country['name']} — "
            f"Capital: {country['capital']} | "
            f"Population: {country['population']:,}"
        )


def main():
    countries = fetch_countries()

    while True:
        print("\n=== Country Explorer ===")
        print("1. Search by name")
        print("2. Filter by region")
        print("3. Quit")

        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            search_by_name(countries)

        elif choice == "2":
            filter_by_region(countries)

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please choose 1, 2, or 3.")


if __name__ == "__main__":
    main()
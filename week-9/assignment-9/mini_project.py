
import requests
import os
import sys


def fetch_countries():
    """Fetch countries from the REST Countries API."""

    url = "https://api.restcountries.com/countries/v5?response_fields=names.common,capitals,region,population"

    api_key = os.getenv("RESTCOUNTRIES_API_KEY")

    headers = {
        "Authorization": f"Bearer {api_key}"
    }

    try:
        response = requests.get(url, headers=headers, timeout=10)

        if response.status_code != 200:
            print("Error: Could not retrieve country data.")
            print("Status code:", response.status_code)
            sys.exit()

        data = response.json()
        country_data = data["data"]["objects"]

        countries = []

        for item in country_data:
            names = item.get("names", {})
            name = names.get("common") or names.get("official", "Unknown")

            capitals = item.get("capitals", [])
            if capitals:
                capital = capitals[0].get("name", "N/A")
            else:
                capital = "N/A"

            country = {
                "name": name,
                "capital": capital,
                "region": item.get("region", "N/A"),
                "population": item.get("population", 0)
            }

            countries.append(country)

        return countries

    except requests.exceptions.RequestException:
        print("Error: Could not connect to the server.")
        sys.exit()


def search_by_name(countries):
    """Search countries using part of their names."""

    search = input("Search: ").lower()

    matches = []

    for country in countries:
        if search in country["name"].lower():
            matches.append(country)

    if matches:
        for country in matches:
            print(
                f'{country["name"]} — Capital: {country["capital"]} | '
                f'Region: {country["region"]} | '
                f'Population: {country["population"]:,}'
            )
    else:
        print("No countries found.")


def filter_by_region(countries):
    """Display countries in a selected region, largest population first."""

    region = input("Enter region: ").lower()

    matches = []

    for country in countries:
        if country["region"].lower() == region:
            matches.append(country)

    matches.sort(key=lambda country: country["population"], reverse=True)

    if matches:
        for country in matches:
            print(
                f'{country["name"]} — Capital: {country["capital"]} | '
                f'Region: {country["region"]} | '
                f'Population: {country["population"]:,}'
            )
    else:
        print("No countries found in that region.")


def main():
    """Run the Country Explorer menu."""

    countries = fetch_countries()

    while True:
        print("\n=== Country Explorer ===")
        print("1. Search by name")
        print("2. Filter by region")
        print("3. Quit")

        choice = input("Choose an option (1-3): ")

        if choice == "1":
            search_by_name(countries)

        elif choice == "2":
            filter_by_region(countries)

        elif choice == "3":
            print("Thank you for using Country Explorer!")
            break

        else:
            print("Invalid option. Please choose 1, 2, or 3.")


if __name__ == "__main__":
    main()

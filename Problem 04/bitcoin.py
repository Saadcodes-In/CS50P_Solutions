import sys
import requests

def main():
    # Ensure the user provided exactly 1 argument
    if len(sys.argv) != 2:
        sys.exit("Missing command-line argument")

    # Try to convert to float
    try:
        bitcoins = float(sys.argv[1])
    except ValueError:
        sys.exit("Command-line argument is not a number")

    # API URL with your API key
    API_KEY = "93fc20f4ea7f89810a0ec985fcd30746f75094532d880ad1b31d1b50eb3b9d18"
    url = f"https://rest.coincap.io/v3/assets/bitcoin?apiKey={API_KEY}"

    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
    except requests.RequestException:
        sys.exit("Error: Could not fetch data from API")

    # Extract price from JSON
    try:
        price = float(data["data"]["priceUsd"])
    except (KeyError, TypeError, ValueError):
        sys.exit("Error: Unexpected data format from API")

    # Calculate total cost
    total_cost = bitcoins * price

    # Print result
    print(f"${total_cost:,.4f}")

if __name__ == "__main__":
    main()
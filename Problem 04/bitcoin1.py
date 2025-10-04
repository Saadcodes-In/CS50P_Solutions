import requests
import sys
def main():
    if len(sys.argv) != 2:
        sys.exit("No cammand line argument")
    try:
        bitcoins = float(sys.argv[1])
        
        
    except requests.RequestException:
        sys.exit("Command line-argument is not a number")
    API_KEY = "93fc20f4ea7f89810a0ec985fcd30746f75094532d880ad1b31d1b50eb3b9d18"
    URl = f"https://rest.coincap.io/v3/assets/bitcoin?apiKey={API_KEY}"
    try:
        response = requests.get(URl)
        response.raise_for_status()
        data = response.json()
    except requests.RequestException:
        sys.exit("Error, unexpected data type")
    try:
        price = float(data["data"]["priceUsd"])
    except (KeyError,ValueError,TypeError):
        sys.exit("Error,unexpected data type from api")
    
    total_cost = bitcoins * price
    print(f"${total_cost:,.4f}")
if __name__ == "__main__":
    main()


    
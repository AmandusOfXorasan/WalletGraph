import os, requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("ETHERSCAN_API_KEY")
BASE_URL = "https://api.etherscan.io/v2/api"

def get_transactions(address, page=1, offset=100):
    if not API_KEY:
        raise RuntimeError("Etherscan API key is missing.")

    params = {
        "chainid": 1,
        "module": "account",
        "action": "txlist",
        "address": address,
        "startblock": 0,
        "endblock": 99999999,
        "page": page,
        "offset": offset,
        "sort": "asc",
        "apikey": API_KEY
    }

    response = requests.get(BASE_URL, params=params, timeout=30)
    response.raise_for_status()

    data = response.json()

    if data["status"] != "1":
        raise RuntimeError(f"Etherscan API error: {data['message']} - {data['result']}")

    return data["result"]
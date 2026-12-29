from models.transaction import Transaction

def etherscan_to_transaction(data):
    return Transaction(
        data["hash"],
        "Ethereum",
        data["from"],
        data["to"],
        int(data["value"]),
        int(data["timeStamp"]),
        int(data["blockNumber"])
    )
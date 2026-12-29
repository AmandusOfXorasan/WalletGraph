from models.relationship import WalletRelationship
from models.wallet import Wallet
from models.transaction import Transaction


class GraphData():
    def __init__(self):
        self.wallets = {}
        self.relationships = {}

    def add_transaction(self, transaction):
        sender = (transaction.chain, transaction.sender)
        recipient = (transaction.chain, transaction.recipient)
        if sender not in self.wallets:
            self.wallets[sender] = Wallet(transaction.sender, transaction.chain)
        if recipient not in self.wallets:
            self.wallets[recipient] = Wallet(transaction.recipient, transaction.chain)
        
        relationship = (
            transaction.chain,
            transaction.sender,
            transaction.recipient
        )
        if relationship not in self.relationships:
            self.relationships[relationship] = WalletRelationship(self.wallets[sender], self.wallets[recipient], [transaction])
        else:
            self.relationships[relationship].transactions.append(transaction)

    def get_wallet(self, address, chain):
        return self.wallets.get((chain, address))
        



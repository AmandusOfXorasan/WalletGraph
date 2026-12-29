from dataclasses import dataclass

@dataclass
class WalletRelationship:
    source:str
    target:str
    transactions:list[Transaction]
from dataclasses import dataclass

@dataclass
class Transaction:
    tx_hash:str
    chain:str
    sender:str
    recipient:str
    value:int
    timestamp:int
    block_number:int

    
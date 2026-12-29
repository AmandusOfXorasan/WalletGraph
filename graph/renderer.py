from graph.wallet_node import WalletNode
from graph.transaction_edge import TransactionEdge

def draw_graph(graph_data, scene, on_wallet_clicked):
    nodes = {}
    for key, wallet in graph_data.wallets.items():
        node = WalletNode(
            wallet.address,
            wallet.chain,
            f"{wallet.address[:6]}...{wallet.address[-4:]}",
            0
        )
        node.clicked.connect(on_wallet_clicked)
        node.setPos(len(nodes) * 220, 0)
        nodes[key] = node
        scene.addItem(node)

    for relationship in graph_data.relationships.values():
        source_key = (
            relationship.source.chain,
            relationship.source.address
        )
        target_key = (
            relationship.target.chain,
            relationship.target.address
        )

        source_node = nodes[source_key]
        target_node = nodes[target_key]

        edge = TransactionEdge(source_node, target_node)
        scene.addItem(edge)
        
    
        


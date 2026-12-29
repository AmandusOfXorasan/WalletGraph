import sys
from PySide6.QtWidgets import(
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QComboBox, QLineEdit, QPushButton, QLabel,
    QGraphicsView, QGraphicsScene, QSplitter)
from PySide6.QtCore import Qt
from PySide6.QtGui import QBrush, QColor, QPen, QTextBlock

from api.ethereum import get_transactions
from api.converters import etherscan_to_transaction
from models.graph_data import GraphData
from models.transaction import Transaction
from graph.renderer import draw_graph

class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("WalletGraph")
        self.resize(800, 600)
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout(central_widget)

        #-------------Search--------------
        self.chain_selector = QComboBox()
        self.chain_selector.addItems(["Ethereum", "Bitcoin", "Solana"])
        self.address_input = QLineEdit()
        self.address_input.setPlaceholderText("Enter wallet address...")
        self.search_button = QPushButton("Search")

        search_layout = QHBoxLayout()
        search_layout.addWidget(self.chain_selector)
        search_layout.addWidget(self.address_input, 1)
        search_layout.addWidget(self.search_button)

        self.search_button.clicked.connect(self.search_wallet)

        #----------Content------------
        self.graph_viewport = QGraphicsView()
        self.graph_scene = QGraphicsScene()
        self.graph_viewport.setScene(self.graph_scene)
        self.splitter = QSplitter(Qt.Orientation.Horizontal)
        self.info_panel = QWidget()
        self.info_box = QVBoxLayout(self.info_panel)
        self.info_title = QLabel("Details")
        self.info_title.setObjectName("infoTitle")
        self.info_desc = QLabel("Select wallet or transaction to view its information.")
        self.info_desc.setWordWrap(True)
        self.info_box.setContentsMargins(16, 16, 16, 16)
        self.info_box.setSpacing(12)
        self.info_box.addWidget(self.info_title)
        self.info_box.addWidget(self.info_desc)
        self.info_box.addStretch()
        self.splitter.addWidget(self.graph_viewport)
        self.splitter.addWidget(self.info_panel)
        self.splitter.setSizes([700,300])
        self.splitter.setStretchFactor(0, 3)
        self.splitter.setStretchFactor(1, 1)
        self.info_panel.setMinimumWidth(240)

        content_layout = QHBoxLayout()
        content_layout.addWidget(self.splitter)

        main_layout.addLayout(search_layout)
        main_layout.addLayout(content_layout, 1)

        self.graph_data = GraphData()

        transactions = [
            Transaction("hash1", "Ethereum", "Alice", "Bob", 100, 1000, 1),
            Transaction("hash2", "Ethereum", "Alice", "Bob", 200, 2000, 2),
            Transaction("hash3", "Ethereum", "Bob", "Alice", 300, 3000, 3),
            Transaction("hash4", "Bitcoin", "Alice", "Bob", 400, 4000, 4)
        ]

        for transaction in transactions:
            self.graph_data.add_transaction(transaction)

        draw_graph(self.graph_data, self.graph_scene, self.show_wallet_info)

        self.statusBar().showMessage("Ready")

    def show_wallet_info(self, node):
        self.info_title.setText(node.label)

        self.info_desc.setText(
            f"Blockchain: {node.chain}\n"
            f"Address: {node.address}"
        )

    def search_wallet(self):
        address = self.address_input.text().strip()
        chain = self.chain_selector.currentText()

        if not address:
            self.statusBar().showMessage("Enter a wallet address.")
            return
        
        if chain != "Ethereum":
            self.statusBar().showMessage("Only Ethereum is currently supported.")
            return
        
        self.statusBar().showMessage("Fetching transactions...")

        try:
            raw_transactions = get_transactions(address, offset=20)
            
            transactions = [
                etherscan_to_transaction(tx)
                for tx in raw_transactions
                if tx["to"]
            ]


            if not transactions:
                self.statusBar().showMessage("No transactions found.")
                return

            self.graph_data = GraphData()

            for transaction in transactions:
                self.graph_data.add_transaction(transaction)

            self.graph_scene.clear()

            draw_graph(
                self.graph_data,
                self.graph_scene,
                self.show_wallet_info
            )

            self.statusBar().showMessage(
                f"Loaded {len(transactions)} transactions"
                f"and {len(self.graph_data.wallets)} wallets."
            )

        except Exception as error:
            self.statusBar().showMessage(f"Error: {error}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()

    sys.exit(app.exec())
import sys
from PySide6.QtWidgets import(
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QComboBox, QLineEdit, QPushButton, QLabel,
    QGraphicsView, QGraphicsScene, QSplitter)
from PySide6.QtCore import Qt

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

        self.statusBar().showMessage("Ready")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()

    sys.exit(app.exec())
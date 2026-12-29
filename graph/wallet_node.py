from PySide6.QtWidgets import QGraphicsObject, QStyle
from PySide6.QtGui import QPainter, QColor, QPen, QBrush
from PySide6.QtCore import QRectF, Qt, Signal

class WalletNode(QGraphicsObject):
    def __init__(self, address, chain, label, trans_count):
        super().__init__()

        self.address = address
        self.chain = chain
        self.label = label
        self.trans_count = trans_count
        self.setFlag(QGraphicsObject.GraphicsItemFlag.ItemIsMovable, True)
        self.setFlag(QGraphicsObject.GraphicsItemFlag.ItemIsSelectable, True)
        self.setFlag(QGraphicsObject.GraphicsItemFlag.ItemSendsGeometryChanges, True)

        self.edges = []


    clicked = Signal(object)

    def mousePressEvent(self, event):
        self.clicked.emit(self)
        super().mousePressEvent(event)

    def boundingRect(self):
        return QRectF(-80, -40, 160, 160)

    def paint(self, painter, option, widget=None):
        colors = {
            "Ethereum": ("#183650", "#3687C8"),
            "Bitcoin": ("#49351D", "#F7931A"),
            "Solana": ("#34264F", "#9945FF"),
        }

        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        rect = self.boundingRect()

        fill, outline = colors.get(
            self.chain,
            ("#333333", "#AAAAAA")
        )

        painter.setBrush(QBrush(QColor(fill)))

        if option.state & QStyle.StateFlag.State_Selected:
            painter.setPen(QPen(QColor("#FFFFFF"), 3))
        else:
            painter.setPen(QPen(QColor(outline), 2))

        painter.drawRoundedRect(rect, 12, 12)

        painter.setPen(QPen(QColor("#FFFFFF")))
        painter.drawText(rect, Qt.AlignmentFlag.AlignCenter, self.label)

    def itemChange(self, change, value):
        if change == QGraphicsObject.GraphicsItemChange.ItemPositionHasChanged:
            for edge in self.edges:
                edge.update_position()

        return super().itemChange(change, value)
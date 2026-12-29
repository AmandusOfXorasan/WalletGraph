from PySide6.QtWidgets import QGraphicsPathItem
from PySide6.QtGui import QColor, QPen, QPainterPath, QPolygonF, QPainter
from PySide6.QtCore import Qt, QPointF

class TransactionEdge(QGraphicsPathItem):
    def __init__(self, source, target):
        super().__init__()

        self.source = source
        self.target = target

        self.arrow_head = QPolygonF()

        self.setPen(QPen(QColor("#8492A6")))
        self.setBrush(QColor("#8492A6"))
        self.setZValue(-1)

        source.edges.append(self)
        target.edges.append(self)

        self.update_position()

        
    
    def update_position(self):
        start = self.source.scenePos()
        end = self.target.scenePos()

        dx = end.x() - start.x()
        dy = end.y() - start.y()

        length = (dx ** 2 + dy ** 2) ** 0.5

        if length == 0:
            return

        offset = 50

        midpoint = QPointF(
            (start.x() + end.x()) / 2,
            (start.y() + end.y()) / 2
        )

        control = QPointF(
            midpoint.x() - (dy / length) * offset,
            midpoint.y() + (dx / length) * offset
        )

        # Find where the curve should meet the target node's border.
        half_width = self.target.boundingRect().width() / 2
        half_height = self.target.boundingRect().height() / 2

        vx = control.x() - end.x()
        vy = control.y() - end.y()

        scale = min(
            half_width / abs(vx) if vx != 0 else float("inf"),
            half_height / abs(vy) if vy != 0 else float("inf")
        )

        tip = QPointF(
            end.x() + vx * scale,
            end.y() + vy * scale
        )

        # Calculate the arrowhead direction.
        dx = tip.x() - control.x()
        dy = tip.y() - control.y()

        length = (dx ** 2 + dy ** 2) ** 0.5

        if length == 0:
            return

        ux = dx / length
        uy = dy / length

        arrow_length = 14
        arrow_width = 6

        base = QPointF(
            tip.x() - ux * arrow_length,
            tip.y() - uy * arrow_length
        )

        perpendicular = QPointF(-uy, ux)

        left = QPointF(
            base.x() + perpendicular.x() * arrow_width,
            base.y() + perpendicular.y() * arrow_width
        )

        right = QPointF(
            base.x() - perpendicular.x() * arrow_width,
            base.y() - perpendicular.y() * arrow_width
        )

        # Draw the curve and triangle in one path.
        path = QPainterPath()
        path.moveTo(start)
        path.quadTo(control, tip)

        self.prepareGeometryChange()

        self.setPath(path)
        self.arrow_head = QPolygonF([tip, left, right])

        self.setPath(path)

    def paint(self, painter, option, widget=None):
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        painter.setPen(self.pen())
        painter.setBrush(Qt.BrushStyle.NoBrush)
        painter.drawPath(self.path())

        painter.setBrush(self.pen().color())
        painter.drawPolygon(self.arrow_head)

    def boundingRect(self):
        return self.path().boundingRect().united(
            self.arrow_head.boundingRect()
        ).adjusted(-3, -3, 3, 3)
from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import QGraphicsScene, QGraphicsView


class EmployeePhotoView(QGraphicsView):
    def __init__(self, parent=None):
        super().__init__(parent)
        scene = QGraphicsScene(self)
        self.setScene(scene)
        self.photo_item = scene.addPixmap(QPixmap())
        self.photo_item.setTransformationMode(Qt.TransformationMode.SmoothTransformation)

    def set_photo(self, pixmap):
        self.photo_item.setPixmap(pixmap)
        self.setSceneRect(self.photo_item.boundingRect())
        self.fit_photo()

    def fit_photo(self):
        self.resetTransform()
        if not self.photo_item.pixmap().isNull():
            self.fitInView(self.photo_item, Qt.AspectRatioMode.KeepAspectRatio)

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self.fit_photo()

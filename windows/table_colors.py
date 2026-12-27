from PySide6.QtCore import Qt
from PySide6.QtGui import QBrush, QColor


def set_cell_color(item, background):
    red, green, blue = (
        channel / 12.92 if channel <= 0.04045 else ((channel + 0.055) / 1.055) ** 2.4
        for channel in background.getRgbF()[:3]
    )
    luminance = 0.2126 * red + 0.7152 * green + 0.0722 * blue
    foreground = Qt.GlobalColor.black if luminance > 0.179 else Qt.GlobalColor.white
    item.setBackground(QBrush(background))
    item.setForeground(QBrush(QColor(foreground)))

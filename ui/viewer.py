"""
Image Viewer - Widget for displaying images with zoom and pan.
"""

import cv2
from PySide6.QtWidgets import QLabel, QScrollArea, QSizePolicy
from PySide6.QtCore import Qt, QPoint
from PySide6.QtGui import QImage, QPixmap


class ImageViewer(QScrollArea):
    """Image viewer with zoom and pan support."""
    
    def __init__(self):
        super().__init__()
        
        # Image label
        self.label = QLabel()
        self.label.setAlignment(Qt.AlignCenter)
        self.label.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.label.setText("Open an image to start")
        self.label.setStyleSheet("""
            QLabel {
                color: #9CA3AF;
                font-size: 14px;
                background-color: #F9FAFB;
                border: 2px dashed #E5E7EB;
                border-radius: 8px;
                padding: 40px;
            }
        """)
        
        self.setWidget(self.label)
        self.setWidgetResizable(True)
        self.setAlignment(Qt.AlignCenter)
        
        # State
        self.pixmap = None
        self.cv_image = None
        self.zoom = 1.0
        self.panning = False
        self.pan_start = QPoint()
    
    def set_image(self, cv_image):
        """Display an OpenCV image."""
        if cv_image is None:
            return
        
        # Clear placeholder style
        self.label.setStyleSheet("QLabel { background-color: #FFFFFF; }")
        self.label.setText("")
        
        self.cv_image = cv_image.copy()
        
        # Convert to QPixmap
        if len(cv_image.shape) == 2:
            h, w = cv_image.shape
            qimg = QImage(cv_image.data.tobytes(), w, h, w, QImage.Format_Grayscale8)
        else:
            rgb = cv2.cvtColor(cv_image, cv2.COLOR_BGR2RGB)
            h, w, c = rgb.shape
            qimg = QImage(rgb.data.tobytes(), w, h, c * w, QImage.Format_RGB888)
        
        self.pixmap = QPixmap.fromImage(qimg)
        self._fit_to_window()
    
    def _fit_to_window(self):
        """Fit image to viewport."""
        if self.pixmap is None:
            return
        
        view = self.viewport().size()
        img = self.pixmap.size()
        
        if img.width() == 0 or img.height() == 0:
            return
        
        self.zoom = min(
            (view.width() - 10) / img.width(),
            (view.height() - 10) / img.height(),
            1.0
        )
        self._update_display()
    
    def _update_display(self):
        """Update the displayed image."""
        if self.pixmap is None:
            return
        
        scaled = self.pixmap.scaled(
            self.pixmap.size() * self.zoom,
            Qt.KeepAspectRatio,
            Qt.SmoothTransformation
        )
        self.label.setPixmap(scaled)
        self.label.adjustSize()
    
    def wheelEvent(self, event):
        """Zoom with mouse wheel."""
        if self.pixmap is None:
            return
        
        if event.angleDelta().y() > 0:
            self.zoom *= 1.15
        else:
            self.zoom /= 1.15
        
        self.zoom = max(0.1, min(5.0, self.zoom))
        self._update_display()
    
    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.panning = True
            self.pan_start = event.pos()
            self.setCursor(Qt.ClosedHandCursor)
    
    def mouseMoveEvent(self, event):
        if self.panning:
            delta = event.pos() - self.pan_start
            self.pan_start = event.pos()
            self.horizontalScrollBar().setValue(
                self.horizontalScrollBar().value() - delta.x()
            )
            self.verticalScrollBar().setValue(
                self.verticalScrollBar().value() - delta.y()
            )
    
    def mouseReleaseEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.panning = False
            self.setCursor(Qt.ArrowCursor)
    
    def resizeEvent(self, event):
        super().resizeEvent(event)
        if self.pixmap:
            self._fit_to_window()

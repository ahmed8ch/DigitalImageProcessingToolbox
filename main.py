"""
Digital Image Processing Toolbox v3
====================================
Entry point for the application.
By Ahmed Hesham Lotfy
"""

import sys
from PySide6.QtWidgets import QApplication
from PySide6.QtCore import Qt

from app.window import MainWindow


def main():
    """Launch the application."""
    # Enable high DPI scaling
    QApplication.setHighDpiScaleFactorRoundingPolicy(
        Qt.HighDpiScaleFactorRoundingPolicy.PassThrough
    )
    
    app = QApplication(sys.argv)
    
    # App metadata
    app.setApplicationName("Digital Image Processing Toolbox")
    app.setApplicationVersion("3.0")
    app.setOrganizationName("DIP Toolbox")
    
    # Use Fusion style for consistent cross-platform appearance
    app.setStyle("Fusion")
    
    window = MainWindow()
    window.show()
    
    sys.exit(app.exec())


if __name__ == "__main__":
    main()

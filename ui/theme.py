"""
Theme - Colors, fonts, and global stylesheet.
"""


class Theme:
    """Clean Light Theme."""
    
    # Backgrounds
    BG_BASE = "#FBFBFB"
    BG_SURFACE = "#FFFFFF"
    BG_HOVER = "#F3F4F6"
    BG_PRESSED = "#E5E7EB"
    
    # Borders
    BORDER = "#E5E5E5"
    BORDER_FOCUS = "#2563EB"
    
    # Text
    TEXT_PRIMARY = "#202020"
    TEXT_SECONDARY = "#757575"
    TEXT_MUTED = "#9CA3AF"
    
    # Accent
    PRIMARY = "#2563EB"
    PRIMARY_HOVER = "#1D4ED8"
    ON_PRIMARY = "#FFFFFF"
    
    # Semantic
    SUCCESS = "#10B981"
    WARNING = "#F59E0B"
    DANGER = "#EF4444"
    
    # Fonts
    FONT = "Segoe UI"
    FONT_SIZE = 13

    @staticmethod
    def stylesheet():
        """Global QSS stylesheet - explicit colors to override system dark mode."""
        return f"""
        * {{
            font-family: "{Theme.FONT}", sans-serif;
            font-size: {Theme.FONT_SIZE}px;
            color: {Theme.TEXT_PRIMARY};
            background-color: transparent;
        }}
        
        QMainWindow {{
            background-color: {Theme.BG_BASE};
        }}
        
        QWidget {{
            background-color: {Theme.BG_BASE};
            color: {Theme.TEXT_PRIMARY};
        }}
        
        /* Tabs */
        QTabWidget {{
            background-color: {Theme.BG_BASE};
        }}
        QTabWidget::pane {{
            border: 1px solid {Theme.BORDER};
            background-color: {Theme.BG_SURFACE};
            border-radius: 8px;
        }}
        QTabBar {{
            background-color: {Theme.BG_BASE};
        }}
        QTabBar::tab {{
            background-color: {Theme.BG_HOVER};
            color: {Theme.TEXT_PRIMARY};
            padding: 8px 16px;
            border-top-left-radius: 6px;
            border-top-right-radius: 6px;
            margin-right: 2px;
        }}
        QTabBar::tab:selected {{
            background-color: {Theme.BG_SURFACE};
            color: {Theme.PRIMARY};
            font-weight: 600;
        }}
        QTabBar::tab:hover:!selected {{
            background-color: {Theme.BG_PRESSED};
        }}
        
        /* GroupBox */
        QGroupBox {{
            border: 1px solid {Theme.BORDER};
            border-radius: 8px;
            margin-top: 20px;
            padding-top: 10px;
            background-color: {Theme.BG_SURFACE};
            color: {Theme.TEXT_PRIMARY};
        }}
        QGroupBox::title {{
            subcontrol-origin: margin;
            padding: 0 8px;
            color: {Theme.PRIMARY};
            font-weight: 700;
            font-size: 11px;
        }}
        
        /* Slider */
        QSlider {{
            background-color: transparent;
        }}
        QSlider::groove:horizontal {{
            height: 6px;
            background-color: #E5E7EB;
            border-radius: 3px;
        }}
        QSlider::handle:horizontal {{
            background-color: {Theme.PRIMARY};
            width: 16px;
            height: 16px;
            margin: -5px 0;
            border-radius: 8px;
        }}
        QSlider::sub-page:horizontal {{
            background-color: {Theme.PRIMARY};
            border-radius: 3px;
        }}
        
        /* SpinBox */
        QSpinBox, QDoubleSpinBox {{
            background-color: {Theme.BG_SURFACE};
            color: {Theme.TEXT_PRIMARY};
            border: 1px solid {Theme.BORDER};
            border-radius: 6px;
            padding: 6px;
        }}
        QSpinBox:focus, QDoubleSpinBox:focus {{
            border-color: {Theme.PRIMARY};
        }}
        QSpinBox::up-button, QSpinBox::down-button,
        QDoubleSpinBox::up-button, QDoubleSpinBox::down-button {{
            background-color: {Theme.BG_HOVER};
            border: none;
            width: 16px;
        }}
        QSpinBox::up-arrow, QDoubleSpinBox::up-arrow {{
            width: 0;
            height: 0;
            border-left: 4px solid transparent;
            border-right: 4px solid transparent;
            border-bottom: 5px solid {Theme.TEXT_SECONDARY};
        }}
        QSpinBox::down-arrow, QDoubleSpinBox::down-arrow {{
            width: 0;
            height: 0;
            border-left: 4px solid transparent;
            border-right: 4px solid transparent;
            border-top: 5px solid {Theme.TEXT_SECONDARY};
        }}
        
        /* TextEdit */
        QTextEdit {{
            background-color: {Theme.BG_SURFACE};
            color: {Theme.TEXT_PRIMARY};
            border: 1px solid {Theme.BORDER};
            border-radius: 6px;
            padding: 8px;
        }}
        QTextEdit:focus {{
            border-color: {Theme.PRIMARY};
        }}
        
        /* Button */
        QPushButton {{
            background-color: {Theme.BG_HOVER};
            color: {Theme.TEXT_PRIMARY};
            border: 1px solid {Theme.BORDER};
            border-radius: 6px;
            padding: 8px 16px;
            font-weight: 500;
        }}
        QPushButton:hover {{
            background-color: {Theme.BG_PRESSED};
        }}
        QPushButton:pressed {{
            background-color: #D1D5DB;
        }}
        
        /* Label */
        QLabel {{
            background-color: transparent;
            color: {Theme.TEXT_PRIMARY};
        }}
        
        /* ScrollArea */
        QScrollArea {{
            background-color: {Theme.BG_SURFACE};
            border: none;
        }}
        
        /* Scrollbar */
        QScrollBar:vertical {{
            width: 8px;
            background-color: transparent;
        }}
        QScrollBar::handle:vertical {{
            background-color: #D1D5DB;
            border-radius: 4px;
            min-height: 40px;
        }}
        QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
            height: 0;
            background-color: transparent;
        }}
        QScrollBar:horizontal {{
            height: 8px;
            background-color: transparent;
        }}
        QScrollBar::handle:horizontal {{
            background-color: #D1D5DB;
            border-radius: 4px;
            min-width: 40px;
        }}
        QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {{
            width: 0;
            background-color: transparent;
        }}
        
        /* Tooltip */
        QToolTip {{
            background-color: #1F2937;
            color: white;
            padding: 4px 8px;
            border-radius: 4px;
            border: none;
        }}
        
        /* Splitter */
        QSplitter {{
            background-color: {Theme.BG_BASE};
        }}
        QSplitter::handle {{
            background-color: {Theme.BORDER};
        }}
        
        /* StatusBar */
        QStatusBar {{
            background-color: {Theme.BG_SURFACE};
            color: {Theme.TEXT_SECONDARY};
            border-top: 1px solid {Theme.BORDER};
        }}
        """

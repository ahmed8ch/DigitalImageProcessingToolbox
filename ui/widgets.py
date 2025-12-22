"""
Custom Widgets - Reusable UI components.
"""

from PySide6.QtWidgets import QPushButton
from .theme import Theme


class ModernButton(QPushButton):
    """Styled button with optional primary variant and tooltip."""
    
    def __init__(self, text, tooltip=None, primary=False, parent=None):
        super().__init__(text, parent)
        self.setMinimumHeight(36)
        if tooltip:
            self.setToolTip(tooltip)
        
        if primary:
            self.setStyleSheet(f"""
                QPushButton {{
                    background-color: {Theme.PRIMARY};
                    color: {Theme.ON_PRIMARY};
                    border: none;
                    border-radius: 6px;
                    padding: 8px 20px;
                    font-weight: 600;
                }}
                QPushButton:hover {{
                    background-color: {Theme.PRIMARY_HOVER};
                }}
            """)

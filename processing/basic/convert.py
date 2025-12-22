"""
Convert - Color space conversions.
"""

import cv2


def to_grayscale(image):
    """
    Convert image to grayscale.
    
    Formula: Gray = 0.299*R + 0.587*G + 0.114*B
    """
    if len(image.shape) == 2:
        return image  # Already grayscale
    return cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

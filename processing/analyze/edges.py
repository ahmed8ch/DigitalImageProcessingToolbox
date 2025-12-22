"""
Edges - Edge detection algorithms.
"""

import cv2
import numpy as np


def laplacian(image):
    """Detect edges using Laplacian (2nd derivative)."""
    if len(image.shape) == 3:
        image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    
    result = cv2.Laplacian(image, cv2.CV_64F)
    result = np.absolute(result)
    return np.uint8(result)


def sobel(image):
    """Detect edges using Sobel operator."""
    if len(image.shape) == 3:
        image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    
    gx = cv2.Sobel(image, cv2.CV_64F, 1, 0, ksize=3)
    gy = cv2.Sobel(image, cv2.CV_64F, 0, 1, ksize=3)
    
    magnitude = np.sqrt(gx**2 + gy**2)
    magnitude = np.uint8(magnitude / magnitude.max() * 255)
    return magnitude

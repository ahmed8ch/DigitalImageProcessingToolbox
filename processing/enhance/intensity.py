"""
Intensity - Intensity transformations.
"""

import cv2
import numpy as np


def negative(image):
    """Invert pixel values. S = 255 - r"""
    return 255 - image


def log_transform(image, c=1):
    """Log transform. S = c * log(1 + r)"""
    img = image.astype(np.float64)
    result = c * np.log1p(img)
    result = (result / result.max()) * 255
    return result.astype(np.uint8)


def gamma_transform(image, gamma):
    """Gamma correction. S = c * r^gamma"""
    img = image.astype(np.float64) / 255.0
    result = np.power(img, gamma) * 255
    return result.astype(np.uint8)


def bitplane_slice(image, bit=7):
    """Extract a single bit plane (0-7)."""
    if len(image.shape) == 3:
        image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    mask = 1 << bit
    result = ((image & mask) >> bit) * 255
    return result.astype(np.uint8)


def graylevel_slice(image, low=100, high=200, preserve=True):
    """Highlight pixels in a specific intensity range."""
    if len(image.shape) == 3:
        image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    
    result = image.copy()
    mask = (image >= low) & (image <= high)
    
    if preserve:
        result[mask] = 255
    else:
        result[~mask] = 0
        result[mask] = 255
    
    return result

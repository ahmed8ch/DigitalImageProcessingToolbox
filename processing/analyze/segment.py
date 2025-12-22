"""
Segment - Segmentation algorithms.
"""

import cv2
import numpy as np
from scipy import ndimage


def threshold(image, value=128):
    """Simple binary thresholding."""
    if len(image.shape) == 3:
        image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    
    _, result = cv2.threshold(image, value, 255, cv2.THRESH_BINARY)
    return result


def log_segmentation(image, sigma=2):
    """Laplacian of Gaussian (LoG) segmentation."""
    if len(image.shape) == 3:
        image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    
    # Apply Gaussian blur
    blurred = ndimage.gaussian_filter(image.astype(float), sigma)
    
    # Apply Laplacian
    result = ndimage.laplace(blurred)
    
    # Normalize
    result = np.absolute(result)
    result = (result / result.max() * 255).astype(np.uint8)
    
    return result

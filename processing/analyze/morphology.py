"""
Morphology - Morphological operations.
"""

import cv2
import numpy as np


def erode(image, ksize=3, iterations=1):
    """Erosion - shrinks bright regions."""
    kernel = np.ones((ksize, ksize), np.uint8)
    return cv2.erode(image, kernel, iterations=iterations)


def dilate(image, ksize=3, iterations=1):
    """Dilation - expands bright regions."""
    kernel = np.ones((ksize, ksize), np.uint8)
    return cv2.dilate(image, kernel, iterations=iterations)


def min_filter(image, ksize=3):
    """Min filter - replaces with minimum in neighborhood."""
    kernel = np.ones((ksize, ksize), np.uint8)
    return cv2.erode(image, kernel)


def max_filter(image, ksize=3):
    """Max filter - replaces with maximum in neighborhood."""
    kernel = np.ones((ksize, ksize), np.uint8)
    return cv2.dilate(image, kernel)

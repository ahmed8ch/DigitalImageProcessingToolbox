"""
Filters - Spatial filtering operations.
"""

import cv2
import numpy as np


def gaussian(image, ksize=5):
    """Gaussian blur filter."""
    return cv2.GaussianBlur(image, (ksize, ksize), 0)


def average(image, ksize=3):
    """Average (mean) filter."""
    kernel = np.ones((ksize, ksize), np.float32) / (ksize * ksize)
    return cv2.filter2D(image, -1, kernel)


def median(image, ksize=3):
    """Median filter - good for salt-and-pepper noise."""
    return cv2.medianBlur(image, ksize)


def pyramidal(image):
    """5x5 Pyramidal weighted filter."""
    kernel = np.array([
        [1, 2, 3, 2, 1],
        [2, 4, 6, 4, 2],
        [3, 6, 9, 6, 3],
        [2, 4, 6, 4, 2],
        [1, 2, 3, 2, 1]
    ], dtype=np.float32)
    kernel = kernel / kernel.sum()
    return cv2.filter2D(image, -1, kernel)


def circular(image):
    """5x5 Circular filter."""
    kernel = np.array([
        [0, 1, 1, 1, 0],
        [1, 1, 1, 1, 1],
        [1, 1, 1, 1, 1],
        [1, 1, 1, 1, 1],
        [0, 1, 1, 1, 0]
    ], dtype=np.float32)
    kernel = kernel / kernel.sum()
    return cv2.filter2D(image, -1, kernel)


def cone(image):
    """5x5 Cone weighted filter."""
    kernel = np.array([
        [0, 0, 1, 0, 0],
        [0, 2, 2, 2, 0],
        [1, 2, 5, 2, 1],
        [0, 2, 2, 2, 0],
        [0, 0, 1, 0, 0]
    ], dtype=np.float32)
    kernel = kernel / kernel.sum()
    return cv2.filter2D(image, -1, kernel)


def sharpen(image):
    """Sharpen using unsharp mask."""
    # Gaussian blur
    blurred = cv2.GaussianBlur(image, (5, 5), 1.0)
    # Unsharp mask: original + (original - blurred) * amount
    sharpened = cv2.addWeighted(image, 1.5, blurred, -0.5, 0)
    return sharpened

"""
Geometric - Translation, rotation, zoom, flip, skew.
"""

import cv2
import numpy as np


def translate(image, tx, ty):
    """Move image by tx, ty pixels."""
    h, w = image.shape[:2]
    M = np.float32([[1, 0, tx], [0, 1, ty]])
    return cv2.warpAffine(image, M, (w, h))


def rotate(image, angle):
    """Rotate image by angle degrees around center."""
    h, w = image.shape[:2]
    center = (w // 2, h // 2)
    M = cv2.getRotationMatrix2D(center, angle, 1.0)
    return cv2.warpAffine(image, M, (w, h))


def zoom(image, factor):
    """Scale image by factor."""
    h, w = image.shape[:2]
    new_h = max(1, int(h * factor))
    new_w = max(1, int(w * factor))
    return cv2.resize(image, (new_w, new_h), interpolation=cv2.INTER_LINEAR)


def flip(image, mode):
    """Flip image. mode: 0=vertical, 1=horizontal, -1=both."""
    return cv2.flip(image, mode)


def skew(image, factor=0.2):
    """Apply shear transformation."""
    h, w = image.shape[:2]
    pts1 = np.float32([[0, 0], [w, 0], [0, h]])
    pts2 = np.float32([[0, 0], [w, 0], [int(factor * w), h]])
    M = cv2.getAffineTransform(pts1, pts2)
    return cv2.warpAffine(image, M, (w, h))

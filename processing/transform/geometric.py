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
    """Zoom into center of image (crop and enlarge).
    
    Factor > 1: zoom in (see less but magnified)
    Factor < 1: zoom out (see more but smaller)
    """
    h, w = image.shape[:2]
    
    # Calculate crop region (center portion)
    crop_h = int(h / factor)
    crop_w = int(w / factor)
    
    # Ensure minimum crop size
    crop_h = max(1, crop_h)
    crop_w = max(1, crop_w)
    
    # Calculate crop start position (center)
    start_y = (h - crop_h) // 2
    start_x = (w - crop_w) // 2
    
    # Crop the center region
    cropped = image[start_y:start_y + crop_h, start_x:start_x + crop_w]
    
    # Resize back to original dimensions
    return cv2.resize(cropped, (w, h), interpolation=cv2.INTER_LINEAR)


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

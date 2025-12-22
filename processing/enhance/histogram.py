"""
Histogram - Histogram operations.
"""

import cv2
import numpy as np


def compute_histogram(image):
    """Compute and visualize histogram as an image."""
    # Convert to grayscale if needed
    if len(image.shape) == 3:
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    else:
        gray = image
    
    # Calculate histogram
    hist = cv2.calcHist([gray], [0], None, [256], [0, 256])
    
    # Create histogram image
    hist_h, hist_w = 200, 256
    hist_img = np.ones((hist_h, hist_w), dtype=np.uint8) * 255
    
    # Normalize and draw
    cv2.normalize(hist, hist, 0, hist_h - 10, cv2.NORM_MINMAX)
    
    for i in range(256):
        cv2.line(
            hist_img,
            (i, hist_h),
            (i, hist_h - int(hist[i][0])),
            0, 1
        )
    
    return hist_img


def equalize(image):
    """Apply histogram equalization."""
    if len(image.shape) == 3:
        # For color: convert to YCrCb, equalize Y, convert back
        ycrcb = cv2.cvtColor(image, cv2.COLOR_BGR2YCrCb)
        ycrcb[:, :, 0] = cv2.equalizeHist(ycrcb[:, :, 0])
        return cv2.cvtColor(ycrcb, cv2.COLOR_YCrCb2BGR)
    else:
        return cv2.equalizeHist(image)

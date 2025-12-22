"""
Info - Image information and statistics.
"""

import numpy as np


def get_pixel_info(image):
    """
    Get image properties and statistics.
    
    Returns dict with: width, height, channels, depth, min, max, mean
    """
    if len(image.shape) == 2:
        h, w = image.shape
        channels = 1
    else:
        h, w, channels = image.shape
    
    return {
        'width': w,
        'height': h,
        'channels': channels,
        'depth': image.dtype.itemsize * 8,
        'min_val': int(np.min(image)),
        'max_val': int(np.max(image)),
        'mean_val': float(np.mean(image))
    }

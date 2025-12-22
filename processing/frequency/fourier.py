"""
Fourier - Frequency domain operations.
"""

import cv2
import numpy as np


def compute_dft(image):
    """Compute DFT and return magnitude spectrum visualization."""
    if len(image.shape) == 3:
        image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    
    # DFT
    dft = cv2.dft(np.float32(image), flags=cv2.DFT_COMPLEX_OUTPUT)
    dft_shift = np.fft.fftshift(dft)
    
    # Magnitude spectrum
    magnitude = cv2.magnitude(dft_shift[:, :, 0], dft_shift[:, :, 1])
    magnitude = np.log1p(magnitude)
    
    # Normalize to 0-255
    magnitude = cv2.normalize(magnitude, None, 0, 255, cv2.NORM_MINMAX)
    return magnitude.astype(np.uint8)


def apply_lowpass(image, cutoff=50):
    """Apply low-pass filter in frequency domain."""
    if len(image.shape) == 3:
        image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    
    h, w = image.shape
    center_h, center_w = h // 2, w // 2
    
    # DFT
    dft = cv2.dft(np.float32(image), flags=cv2.DFT_COMPLEX_OUTPUT)
    dft_shift = np.fft.fftshift(dft)
    
    # Create low-pass mask
    mask = np.zeros((h, w, 2), np.float32)
    cv2.circle(mask, (center_w, center_h), cutoff, (1, 1), -1)
    
    # Apply mask and inverse DFT
    filtered = dft_shift * mask
    f_ishift = np.fft.ifftshift(filtered)
    result = cv2.idft(f_ishift)
    result = cv2.magnitude(result[:, :, 0], result[:, :, 1])
    
    return cv2.normalize(result, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)


def apply_highpass(image, cutoff=50):
    """Apply high-pass filter in frequency domain."""
    if len(image.shape) == 3:
        image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    
    h, w = image.shape
    center_h, center_w = h // 2, w // 2
    
    # DFT
    dft = cv2.dft(np.float32(image), flags=cv2.DFT_COMPLEX_OUTPUT)
    dft_shift = np.fft.fftshift(dft)
    
    # Create high-pass mask (inverse of low-pass)
    mask = np.ones((h, w, 2), np.float32)
    cv2.circle(mask, (center_w, center_h), cutoff, (0, 0), -1)
    
    # Apply mask and inverse DFT
    filtered = dft_shift * mask
    f_ishift = np.fft.ifftshift(filtered)
    result = cv2.idft(f_ishift)
    result = cv2.magnitude(result[:, :, 0], result[:, :, 1])
    
    return cv2.normalize(result, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)

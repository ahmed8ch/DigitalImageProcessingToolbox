"""
Compression - DCT and Huffman compression.
"""

import cv2
import numpy as np
from collections import Counter


def dct_compress(image, quality=50):
    """
    DCT-based lossy compression (JPEG-style).
    Returns compressed image.
    """
    if len(image.shape) == 3:
        image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    
    h, w = image.shape
    # Pad to multiple of 8
    h_pad = (8 - h % 8) % 8
    w_pad = (8 - w % 8) % 8
    padded = np.pad(image, ((0, h_pad), (0, w_pad)), mode='edge')
    
    # Quantization matrix scaled by quality
    Q = np.array([
        [16, 11, 10, 16, 24, 40, 51, 61],
        [12, 12, 14, 19, 26, 58, 60, 55],
        [14, 13, 16, 24, 40, 57, 69, 56],
        [14, 17, 22, 29, 51, 87, 80, 62],
        [18, 22, 37, 56, 68, 109, 103, 77],
        [24, 35, 55, 64, 81, 104, 113, 92],
        [49, 64, 78, 87, 103, 121, 120, 101],
        [72, 92, 95, 98, 112, 100, 103, 99]
    ], dtype=np.float32)
    
    scale = 50.0 / quality if quality < 50 else (100 - quality) / 50.0 + 0.001
    Q = Q * scale
    Q = np.clip(Q, 1, 255)
    
    result = np.zeros_like(padded, dtype=np.float32)
    
    # Process 8x8 blocks
    for i in range(0, padded.shape[0], 8):
        for j in range(0, padded.shape[1], 8):
            block = padded[i:i+8, j:j+8].astype(np.float32) - 128
            dct_block = cv2.dct(block)
            quantized = np.round(dct_block / Q)
            dequantized = quantized * Q
            idct_block = cv2.idct(dequantized)
            result[i:i+8, j:j+8] = idct_block + 128
    
    # Remove padding and clip
    result = result[:h, :w]
    return np.clip(result, 0, 255).astype(np.uint8)


def huffman_stats(image):
    """
    Calculate Huffman encoding statistics.
    Returns compression info string.
    """
    if len(image.shape) == 3:
        image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    
    flat = image.flatten()
    original_bits = len(flat) * 8
    
    # Count frequencies
    freq = Counter(flat)
    
    # Simplified entropy calculation
    total = len(flat)
    entropy = sum(-count/total * np.log2(count/total) for count in freq.values())
    
    compressed_bits = int(entropy * total)
    ratio = original_bits / max(compressed_bits, 1)
    
    return f"Original: {original_bits//8} bytes\nCompressed: ~{compressed_bits//8} bytes\nRatio: {ratio:.2f}:1"

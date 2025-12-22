# Digital Image Processing Toolbox

An image processing application built with Python, PySide6, and OpenCV.

## Features

- **10 organized tabs** with 34 image processing functions
- **Clean, modular code structure** - separated UI, handlers, and processing
- **Tooltips on all buttons** - hover for function descriptions
- **Light theme** that works with Windows dark mode
- **Fusion style** for consistent cross-platform appearance

### Tabs & Functions

| Tab        | Functions                                                     |
| ---------- | ------------------------------------------------------------- |
| Basic      | Grayscale, Image Info                                         |
| Histogram  | Show Histogram, Equalize                                      |
| Transform  | Translate, Rotate, Zoom (center crop), Flip H/V, Skew         |
| Intensity  | Negative, Log, Gamma, Bit-plane, Gray Level Slice             |
| Filters    | Gaussian, Average, Median, Sharpen, Pyramidal, Circular, Cone |
| Morphology | Erosion (Min), Dilation (Max)                                 |
| Edges      | Laplacian, Sobel                                              |
| Segment    | Threshold, LoG Segmentation                                   |
| Frequency  | DFT Spectrum, Low-pass, High-pass                             |
| Compress   | DCT Compression, Huffman Stats                                |

## Installation

```bash
python -m venv venv
.\venv\Scripts\activate  # Windows
pip install -r requirements.txt
python main.py
```

## Requirements

- Python 3.8+
- PySide6
- OpenCV
- NumPy
- SciPy

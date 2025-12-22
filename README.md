# Digital Image Processing Toolbox

An image processing application built with Python, PySide6, and OpenCV.

**Author:** Ahmed Hesham Lotfy

## Features

- **10 organized tabs** with 35+ image processing functions
- **Clean, modular code structure** - separated UI, handlers, and processing
- **Light theme** that works with Windows dark mode

### Tabs & Functions

| Tab        | Functions                                            |
| ---------- | ---------------------------------------------------- |
| Basic      | Grayscale, Image Info                                |
| Histogram  | Show Histogram, Equalize                             |
| Transform  | Translate, Rotate, Zoom, Flip H/V, Skew              |
| Intensity  | Negative, Log, Gamma, Bit-plane, Gray Level Slice    |
| Filters    | Gaussian, Average, Median, Pyramidal, Circular, Cone |
| Morphology | Erosion, Dilation, Min Filter, Max Filter            |
| Edges      | Laplacian, Sobel                                     |
| Segment    | Threshold, LoG Segmentation                          |
| Frequency  | DFT Spectrum, Low-pass, High-pass                    |
| Advanced   | DCT Compression, Huffman Stats                       |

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

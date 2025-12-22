"""
Window - Main application window (UI setup only).
"""

from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QSplitter,
    QTabWidget, QGroupBox, QLabel, QSpinBox, QDoubleSpinBox,
    QSlider, QTextEdit, QStatusBar
)
from PySide6.QtCore import Qt

from ui.theme import Theme
from ui.widgets import ModernButton
from ui.viewer import ImageViewer
from .handlers import Handlers


class MainWindow(QMainWindow, Handlers):
    """Main application window."""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Digital Image Processing Toolbox")
        self.resize(1300, 900)
        self.setStyleSheet(Theme.stylesheet())
        
        # State
        self.original_image = None
        self.current_image = None
        self.history = []
        
        self._setup_ui()
    
    def _setup_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)
        layout.setContentsMargins(16, 16, 16, 16)
        layout.setSpacing(12)
        
        # Header
        header = QHBoxLayout()
        title = QLabel("Digital Image Processing Toolbox")
        title.setStyleSheet(f"font-size: 18px; font-weight: 700; color: {Theme.TEXT_PRIMARY}; background-color: transparent;")
        header.addWidget(title)
        header.addStretch()
        
        # Toolbar
        btn_open = ModernButton("Open")
        btn_open.setToolTip("Open an image file (PNG, JPG, BMP)")
        btn_open.clicked.connect(self.open_image)
        btn_undo = ModernButton("Undo")
        btn_undo.setToolTip("Undo last operation")
        btn_undo.clicked.connect(self.undo)
        btn_reset = ModernButton("Reset")
        btn_reset.setToolTip("Reset to original image")
        btn_reset.clicked.connect(self.reset)
        header.addWidget(btn_open)
        header.addWidget(btn_undo)
        header.addWidget(btn_reset)
        layout.addLayout(header)
        
        # Main splitter
        splitter = QSplitter(Qt.Vertical)
        
        # Viewers
        viewers = QWidget()
        v_layout = QHBoxLayout(viewers)
        v_layout.setContentsMargins(0, 0, 0, 0)
        
        self.original_viewer = ImageViewer()
        self.processed_viewer = ImageViewer()
        v_layout.addWidget(self._card("ORIGINAL", self.original_viewer))
        v_layout.addWidget(self._card("RESULT", self.processed_viewer))
        splitter.addWidget(viewers)
        
        # Tabs
        self.tabs = QTabWidget()
        self._create_tabs()
        splitter.addWidget(self.tabs)
        
        splitter.setSizes([500, 320])
        layout.addWidget(splitter)
        
        # Status bar
        self.setStatusBar(QStatusBar())
        self.status("Ready - Open an image to start")
    
    def _card(self, title, widget):
        card = QWidget()
        card.setStyleSheet(f"background-color: {Theme.BG_SURFACE}; border-radius: 8px;")
        layout = QVBoxLayout(card)
        layout.setContentsMargins(0, 0, 0, 0)
        lbl = QLabel(f"  {title}")
        lbl.setStyleSheet(f"color: {Theme.TEXT_MUTED}; font-weight: 700; padding: 8px; background-color: transparent;")
        layout.addWidget(lbl)
        layout.addWidget(widget)
        return card
    
    def _create_tabs(self):
        self._tab_basic()
        self._tab_histogram()
        self._tab_transform()
        self._tab_intensity()
        self._tab_filters()
        self._tab_morphology()
        self._tab_edges()
        self._tab_segment()
        self._tab_frequency()
        self._tab_advanced()
    
    # =========================================================================
    # TAB 1: BASIC
    # =========================================================================
    def _tab_basic(self):
        tab = QWidget()
        layout = QHBoxLayout(tab)
        
        g = QGroupBox("Basic Operations")
        l = QVBoxLayout(g)
        
        btn1 = ModernButton("Grayscale", "Convert image to grayscale (remove color)")
        btn1.clicked.connect(self.do_grayscale)
        l.addWidget(btn1)
        
        btn2 = ModernButton("Image Info", "Show image dimensions, channels, min/max values")
        btn2.clicked.connect(self.do_info)
        l.addWidget(btn2)
        
        l.addStretch()
        layout.addWidget(g)
        layout.addStretch()
        self.tabs.addTab(tab, "Basic")
    
    # =========================================================================
    # TAB 2: HISTOGRAM
    # =========================================================================
    def _tab_histogram(self):
        tab = QWidget()
        layout = QHBoxLayout(tab)
        
        g = QGroupBox("Histogram")
        l = QVBoxLayout(g)
        
        btn1 = ModernButton("Show Histogram", "Display intensity distribution graph")
        btn1.clicked.connect(self.do_histogram)
        l.addWidget(btn1)
        
        btn2 = ModernButton("Equalize", "Enhance contrast by redistributing intensities")
        btn2.clicked.connect(self.do_equalize)
        l.addWidget(btn2)
        
        l.addStretch()
        layout.addWidget(g)
        layout.addStretch()
        self.tabs.addTab(tab, "Histogram")
    
    # =========================================================================
    # TAB 3: TRANSFORM
    # =========================================================================
    def _tab_transform(self):
        tab = QWidget()
        layout = QHBoxLayout(tab)
        
        # Translation
        g1 = QGroupBox("Translation")
        l1 = QVBoxLayout(g1)
        
        row1 = QHBoxLayout()
        row1.addWidget(QLabel("X:"))
        self.tx_spin = QSpinBox()
        self.tx_spin.setRange(-500, 500)
        self.tx_spin.setValue(50)
        row1.addWidget(self.tx_spin)
        row1.addWidget(QLabel("Y:"))
        self.ty_spin = QSpinBox()
        self.ty_spin.setRange(-500, 500)
        self.ty_spin.setValue(50)
        row1.addWidget(self.ty_spin)
        l1.addLayout(row1)
        
        btn1 = ModernButton("Translate", "Shift image by X and Y pixels")
        btn1.clicked.connect(self.do_translate)
        l1.addWidget(btn1)
        layout.addWidget(g1)
        
        # Rotation
        g2 = QGroupBox("Rotation")
        l2 = QVBoxLayout(g2)
        
        row2 = QHBoxLayout()
        row2.addWidget(QLabel("Angle:"))
        self.angle_spin = QSpinBox()
        self.angle_spin.setRange(-360, 360)
        self.angle_spin.setValue(90)
        self.angle_spin.setSuffix("°")
        row2.addWidget(self.angle_spin)
        l2.addLayout(row2)
        
        btn2 = ModernButton("Rotate", "Rotate image by specified angle")
        btn2.clicked.connect(self.do_rotate)
        l2.addWidget(btn2)
        layout.addWidget(g2)
        
        # Zoom
        g3 = QGroupBox("Zoom")
        l3 = QVBoxLayout(g3)
        
        row3 = QHBoxLayout()
        row3.addWidget(QLabel("Factor:"))
        self.zoom_spin = QDoubleSpinBox()
        self.zoom_spin.setRange(0.1, 5.0)
        self.zoom_spin.setValue(2.0)
        self.zoom_spin.setSingleStep(0.1)
        row3.addWidget(self.zoom_spin)
        l3.addLayout(row3)
        
        btn3 = ModernButton("Zoom", "Scale image by factor (enlarge or shrink)")
        btn3.clicked.connect(self.do_zoom)
        l3.addWidget(btn3)
        layout.addWidget(g3)
        
        # Flip & Skew
        g4 = QGroupBox("Flip / Skew")
        l4 = QVBoxLayout(g4)
        
        btn4 = ModernButton("Flip H", "Mirror image horizontally (left-right)")
        btn4.clicked.connect(self.do_flip_h)
        l4.addWidget(btn4)
        
        btn5 = ModernButton("Flip V", "Mirror image vertically (up-down)")
        btn5.clicked.connect(self.do_flip_v)
        l4.addWidget(btn5)
        
        btn6 = ModernButton("Skew", "Shear/slant the image")
        btn6.clicked.connect(self.do_skew)
        l4.addWidget(btn6)
        
        layout.addWidget(g4)
        layout.addStretch()
        self.tabs.addTab(tab, "Transform")
    
    # =========================================================================
    # TAB 4: INTENSITY
    # =========================================================================
    def _tab_intensity(self):
        tab = QWidget()
        layout = QHBoxLayout(tab)
        
        # Basic
        g1 = QGroupBox("Transforms")
        l1 = QVBoxLayout(g1)
        
        btn1 = ModernButton("Negative", "Invert intensities (255 - pixel value)")
        btn1.clicked.connect(self.do_negative)
        l1.addWidget(btn1)
        
        btn2 = ModernButton("Log", "Logarithmic transform (expand dark regions)")
        btn2.clicked.connect(self.do_log)
        l1.addWidget(btn2)
        
        l1.addStretch()
        layout.addWidget(g1)
        
        # Gamma
        g2 = QGroupBox("Gamma")
        l2 = QVBoxLayout(g2)
        
        row = QHBoxLayout()
        row.addWidget(QLabel("γ:"))
        self.gamma_spin = QDoubleSpinBox()
        self.gamma_spin.setRange(0.1, 5.0)
        self.gamma_spin.setValue(0.5)
        self.gamma_spin.setSingleStep(0.1)
        row.addWidget(self.gamma_spin)
        l2.addLayout(row)
        
        btn3 = ModernButton("Apply Gamma", "Power-law transform (adjust brightness/contrast)")
        btn3.clicked.connect(self.do_gamma)
        l2.addWidget(btn3)
        l2.addStretch()
        layout.addWidget(g2)
        
        # Bit-plane
        g3 = QGroupBox("Bit-plane")
        l3 = QVBoxLayout(g3)
        
        row2 = QHBoxLayout()
        row2.addWidget(QLabel("Bit:"))
        self.bitplane_spin = QSpinBox()
        self.bitplane_spin.setRange(0, 7)
        self.bitplane_spin.setValue(7)
        row2.addWidget(self.bitplane_spin)
        l3.addLayout(row2)
        
        btn4 = ModernButton("Slice", "Extract single bit plane (0=LSB, 7=MSB)")
        btn4.clicked.connect(self.do_bitplane)
        l3.addWidget(btn4)
        l3.addStretch()
        layout.addWidget(g3)
        
        # Gray Level
        g4 = QGroupBox("Gray Level Slice")
        l4 = QVBoxLayout(g4)
        
        row3 = QHBoxLayout()
        row3.addWidget(QLabel("Low:"))
        self.gray_low_spin = QSpinBox()
        self.gray_low_spin.setRange(0, 255)
        self.gray_low_spin.setValue(100)
        row3.addWidget(self.gray_low_spin)
        row3.addWidget(QLabel("High:"))
        self.gray_high_spin = QSpinBox()
        self.gray_high_spin.setRange(0, 255)
        self.gray_high_spin.setValue(200)
        row3.addWidget(self.gray_high_spin)
        l4.addLayout(row3)
        
        btn5 = ModernButton("Slice", "Highlight pixels within intensity range")
        btn5.clicked.connect(self.do_graylevel)
        l4.addWidget(btn5)
        l4.addStretch()
        layout.addWidget(g4)
        
        layout.addStretch()
        self.tabs.addTab(tab, "Intensity")
    
    # =========================================================================
    # TAB 5: FILTERS
    # =========================================================================
    def _tab_filters(self):
        tab = QWidget()
        layout = QHBoxLayout(tab)
        
        g = QGroupBox("Spatial Filters")
        l = QVBoxLayout(g)
        
        for name, tooltip, func in [
            ("Gaussian", "Blur using weighted average (smooth edges)", self.do_gaussian),
            ("Average", "Simple blur using mean of neighbors", self.do_average),
            ("Median", "Remove salt-and-pepper noise", self.do_median),
            ("Sharpen", "Enhance edges using unsharp mask", self.do_sharpen),
            ("Pyramidal", "5x5 pyramidal weighted blur", self.do_pyramidal),
            ("Circular", "5x5 circular mask blur", self.do_circular),
            ("Cone", "5x5 cone weighted blur", self.do_cone),
        ]:
            btn = ModernButton(name, tooltip)
            btn.clicked.connect(func)
            l.addWidget(btn)
        
        layout.addWidget(g)
        layout.addStretch()
        self.tabs.addTab(tab, "Filters")
    
    # =========================================================================
    # TAB 6: MORPHOLOGY
    # =========================================================================
    def _tab_morphology(self):
        tab = QWidget()
        layout = QHBoxLayout(tab)
        
        g = QGroupBox("Morphological Operations")
        l = QVBoxLayout(g)
        
        for name, tooltip, func in [
            ("Erosion", "Shrink bright regions (uses min)", self.do_erode),
            ("Dilation", "Expand bright regions (uses max)", self.do_dilate),
            ("Min Filter", "Replace each pixel with minimum neighbor", self.do_min),
            ("Max Filter", "Replace each pixel with maximum neighbor", self.do_max),
        ]:
            btn = ModernButton(name, tooltip)
            btn.clicked.connect(func)
            l.addWidget(btn)
        
        l.addStretch()
        layout.addWidget(g)
        layout.addStretch()
        self.tabs.addTab(tab, "Morphology")
    
    # =========================================================================
    # TAB 7: EDGE DETECTION
    # =========================================================================
    def _tab_edges(self):
        tab = QWidget()
        layout = QHBoxLayout(tab)
        
        g = QGroupBox("Edge Detection")
        l = QVBoxLayout(g)
        
        btn1 = ModernButton("Laplacian", "2nd derivative edge detector (all directions)")
        btn1.clicked.connect(self.do_laplacian)
        l.addWidget(btn1)
        
        btn2 = ModernButton("Sobel", "1st derivative edge detector (gradient-based)")
        btn2.clicked.connect(self.do_sobel)
        l.addWidget(btn2)
        
        l.addStretch()
        layout.addWidget(g)
        layout.addStretch()
        self.tabs.addTab(tab, "Edges")
    
    # =========================================================================
    # TAB 8: SEGMENTATION
    # =========================================================================
    def _tab_segment(self):
        tab = QWidget()
        layout = QHBoxLayout(tab)
        
        g = QGroupBox("Segmentation")
        l = QVBoxLayout(g)
        
        row = QHBoxLayout()
        row.addWidget(QLabel("Threshold:"))
        self.thresh_slider = QSlider(Qt.Horizontal)
        self.thresh_slider.setRange(0, 255)
        self.thresh_slider.setValue(128)
        row.addWidget(self.thresh_slider)
        self.thresh_label = QLabel("128")
        row.addWidget(self.thresh_label)
        self.thresh_slider.valueChanged.connect(lambda v: self.thresh_label.setText(str(v)))
        l.addLayout(row)
        
        btn1 = ModernButton("Threshold", "Binary segmentation using threshold value")
        btn1.clicked.connect(self.do_threshold)
        l.addWidget(btn1)
        
        btn2 = ModernButton("LoG Segment", "Laplacian of Gaussian segmentation")
        btn2.clicked.connect(self.do_log_segment)
        l.addWidget(btn2)
        
        l.addStretch()
        layout.addWidget(g)
        layout.addStretch()
        self.tabs.addTab(tab, "Segment")
    
    # =========================================================================
    # TAB 9: FREQUENCY
    # =========================================================================
    def _tab_frequency(self):
        tab = QWidget()
        layout = QHBoxLayout(tab)
        
        g = QGroupBox("Frequency Domain")
        l = QVBoxLayout(g)
        
        btn1 = ModernButton("DFT Spectrum", "Show frequency domain magnitude spectrum")
        btn1.clicked.connect(self.do_dft)
        l.addWidget(btn1)
        
        row = QHBoxLayout()
        row.addWidget(QLabel("Cutoff:"))
        self.cutoff_spin = QSpinBox()
        self.cutoff_spin.setRange(1, 200)
        self.cutoff_spin.setValue(50)
        row.addWidget(self.cutoff_spin)
        l.addLayout(row)
        
        btn2 = ModernButton("Low-pass", "Remove high frequencies (blur/smooth)")
        btn2.clicked.connect(self.do_lowpass)
        l.addWidget(btn2)
        
        btn3 = ModernButton("High-pass", "Remove low frequencies (sharpen/edges)")
        btn3.clicked.connect(self.do_highpass)
        l.addWidget(btn3)
        
        l.addStretch()
        layout.addWidget(g)
        layout.addStretch()
        self.tabs.addTab(tab, "Frequency")
    
    # =========================================================================
    # TAB 10: ADVANCED
    # =========================================================================
    def _tab_advanced(self):
        tab = QWidget()
        layout = QHBoxLayout(tab)
        
        # Compression
        g1 = QGroupBox("Compression")
        l1 = QVBoxLayout(g1)
        
        row = QHBoxLayout()
        row.addWidget(QLabel("Quality:"))
        self.quality_slider = QSlider(Qt.Horizontal)
        self.quality_slider.setRange(1, 100)
        self.quality_slider.setValue(50)
        row.addWidget(self.quality_slider)
        self.quality_label = QLabel("50%")
        row.addWidget(self.quality_label)
        self.quality_slider.valueChanged.connect(lambda v: self.quality_label.setText(f"{v}%"))
        l1.addLayout(row)
        
        btn1 = ModernButton("DCT Compress", "Discrete Cosine Transform compression")
        btn1.clicked.connect(self.do_dct)
        l1.addWidget(btn1)
        
        btn2 = ModernButton("Huffman Stats", "Calculate Huffman encoding statistics")
        btn2.clicked.connect(self.do_huffman)
        l1.addWidget(btn2)
        
        self.compression_info = QTextEdit()
        self.compression_info.setReadOnly(True)
        self.compression_info.setMaximumHeight(60)
        self.compression_info.setPlaceholderText("Compression stats...")
        l1.addWidget(self.compression_info)
        
        layout.addWidget(g1)
        
        layout.addStretch()
        self.tabs.addTab(tab, "Advanced")

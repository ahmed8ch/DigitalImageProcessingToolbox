"""
Handlers - All button click handlers separated from UI.
"""

import cv2
from PySide6.QtWidgets import QFileDialog, QMessageBox

from processing.basic import convert, info
from processing.transform import geometric
from processing.enhance import histogram, intensity, filters
from processing.analyze import edges, segment, morphology
from processing.frequency import fourier
from processing.advanced import compression


class Handlers:
    """Mixin class containing all event handlers."""
    
    # =========================================================================
    # FILE OPERATIONS
    # =========================================================================
    
    def open_image(self):
        path, _ = QFileDialog.getOpenFileName(
            self, "Open Image", "", "Images (*.png *.jpg *.jpeg *.bmp)"
        )
        if path:
            self.original_image = cv2.imread(path)
            if self.original_image is not None:
                self.current_image = self.original_image.copy()
                self.history = []
                self._update_viewers()
                self.status(f"Loaded: {path.split('/')[-1]}")
    
    def undo(self):
        if self.history:
            self.current_image = self.history.pop()
            self._update_viewers(keep_original=True)
            self.status("Undo")
        else:
            self.status("Nothing to undo")
    
    def reset(self):
        if self.original_image is not None:
            self.current_image = self.original_image.copy()
            self.history = []
            self._update_viewers()
            self.status("Reset to original")
    
    # =========================================================================
    # BASIC
    # =========================================================================
    
    def do_grayscale(self):
        if not self._check(): return
        self._save()
        self.current_image = convert.to_grayscale(self.current_image)
        self._update_viewers(keep_original=True)
        self.status("Grayscale")
    
    def do_info(self):
        if not self._check(): return
        data = info.get_pixel_info(self.current_image)
        QMessageBox.information(self, "Image Info",
            f"Size: {data['width']} x {data['height']}\n"
            f"Channels: {data['channels']}\n"
            f"Min: {data['min_val']} | Max: {data['max_val']}\n"
            f"Mean: {data['mean_val']:.2f}")
    
    # =========================================================================
    # HISTOGRAM
    # =========================================================================
    
    def do_histogram(self):
        if not self._check(): return
        hist_img = histogram.compute_histogram(self.current_image)
        self.processed_viewer.set_image(hist_img)
        self.status("Histogram")
    
    def do_equalize(self):
        if not self._check(): return
        self._save()
        self.current_image = histogram.equalize(self.current_image)
        self._update_viewers(keep_original=True)
        self.status("Equalized")
    
    # =========================================================================
    # TRANSFORM
    # =========================================================================
    
    def do_translate(self):
        if not self._check(): return
        self._save()
        tx = self.tx_spin.value()
        ty = self.ty_spin.value()
        self.current_image = geometric.translate(self.current_image, tx, ty)
        self._update_viewers(keep_original=True)
        self.status(f"Translate ({tx}, {ty})")
    
    def do_rotate(self):
        if not self._check(): return
        self._save()
        angle = self.angle_spin.value()
        self.current_image = geometric.rotate(self.current_image, angle)
        self._update_viewers(keep_original=True)
        self.status(f"Rotate {angle}°")
    
    def do_zoom(self):
        if not self._check(): return
        
        factor = self.zoom_spin.value()
        h, w = self.current_image.shape[:2]
        new_h, new_w = int(h * factor), int(w * factor)
        
        # Check if resulting image would be too large (prevents crash)
        # Limit to ~100 megapixels which is about 4GB for color image
        max_pixels = 100_000_000
        if new_h * new_w > max_pixels:
            QMessageBox.warning(self, "Zoom Error", 
                f"Cannot zoom {factor}x - result would be {new_w}x{new_h} pixels.\n\n"
                f"Please use a smaller zoom factor.")
            return
        
        self._save()
        try:
            self.current_image = geometric.zoom(self.current_image, factor)
            self._update_viewers(keep_original=True)
            self.status(f"Zoom {factor}x ({new_w}x{new_h})")
        except Exception as e:
            self.history.pop()  # Remove saved state since zoom failed
            QMessageBox.warning(self, "Zoom Error", f"Zoom failed: {e}")
            self.status("Zoom failed")
    
    def do_flip_h(self):
        if not self._check(): return
        self._save()
        self.current_image = geometric.flip(self.current_image, 1)
        self._update_viewers(keep_original=True)
        self.status("Flip H")
    
    def do_flip_v(self):
        if not self._check(): return
        self._save()
        self.current_image = geometric.flip(self.current_image, 0)
        self._update_viewers(keep_original=True)
        self.status("Flip V")
    
    def do_skew(self):
        if not self._check(): return
        self._save()
        self.current_image = geometric.skew(self.current_image)
        self._update_viewers(keep_original=True)
        self.status("Skew")
    
    # =========================================================================
    # INTENSITY
    # =========================================================================
    
    def do_negative(self):
        if not self._check(): return
        self._save()
        self.current_image = intensity.negative(self.current_image)
        self._update_viewers(keep_original=True)
        self.status("Negative")
    
    def do_log(self):
        if not self._check(): return
        self._save()
        self.current_image = intensity.log_transform(self.current_image)
        self._update_viewers(keep_original=True)
        self.status("Log Transform")
    
    def do_gamma(self):
        if not self._check(): return
        self._save()
        gamma = self.gamma_spin.value()
        self.current_image = intensity.gamma_transform(self.current_image, gamma)
        self._update_viewers(keep_original=True)
        self.status(f"Gamma {gamma}")
    
    def do_bitplane(self):
        if not self._check(): return
        self._save()
        bit = self.bitplane_spin.value()
        self.current_image = intensity.bitplane_slice(self.current_image, bit)
        self._update_viewers(keep_original=True)
        self.status(f"Bit-plane {bit}")
    
    def do_graylevel(self):
        if not self._check(): return
        self._save()
        low = self.gray_low_spin.value()
        high = self.gray_high_spin.value()
        self.current_image = intensity.graylevel_slice(self.current_image, low, high)
        self._update_viewers(keep_original=True)
        self.status(f"Gray Level Slice [{low}-{high}]")
    
    # =========================================================================
    # FILTERS
    # =========================================================================
    
    def do_gaussian(self):
        if not self._check(): return
        self._save()
        self.current_image = filters.gaussian(self.current_image)
        self._update_viewers(keep_original=True)
        self.status("Gaussian")
    
    def do_average(self):
        if not self._check(): return
        self._save()
        self.current_image = filters.average(self.current_image)
        self._update_viewers(keep_original=True)
        self.status("Average")
    
    def do_pyramidal(self):
        if not self._check(): return
        self._save()
        self.current_image = filters.pyramidal(self.current_image)
        self._update_viewers(keep_original=True)
        self.status("Pyramidal")
    
    def do_circular(self):
        if not self._check(): return
        self._save()
        self.current_image = filters.circular(self.current_image)
        self._update_viewers(keep_original=True)
        self.status("Circular")
    
    def do_cone(self):
        if not self._check(): return
        self._save()
        self.current_image = filters.cone(self.current_image)
        self._update_viewers(keep_original=True)
        self.status("Cone")
    
    def do_median(self):
        if not self._check(): return
        self._save()
        self.current_image = filters.median(self.current_image)
        self._update_viewers(keep_original=True)
        self.status("Median")
    
    def do_sharpen(self):
        if not self._check(): return
        self._save()
        self.current_image = filters.sharpen(self.current_image)
        self._update_viewers(keep_original=True)
        self.status("Sharpened")
    
    # =========================================================================
    # MORPHOLOGY
    # =========================================================================
    
    def do_erode(self):
        if not self._check(): return
        self._save()
        self.current_image = morphology.erode(self.current_image)
        self._update_viewers(keep_original=True)
        self.status("Erosion")
    
    def do_dilate(self):
        if not self._check(): return
        self._save()
        self.current_image = morphology.dilate(self.current_image)
        self._update_viewers(keep_original=True)
        self.status("Dilation")
    
    def do_min(self):
        if not self._check(): return
        self._save()
        self.current_image = morphology.min_filter(self.current_image)
        self._update_viewers(keep_original=True)
        self.status("Min Filter")
    
    def do_max(self):
        if not self._check(): return
        self._save()
        self.current_image = morphology.max_filter(self.current_image)
        self._update_viewers(keep_original=True)
        self.status("Max Filter")
    
    # =========================================================================
    # EDGE DETECTION
    # =========================================================================
    
    def do_laplacian(self):
        if not self._check(): return
        self._save()
        self.current_image = edges.laplacian(self.current_image)
        self._update_viewers(keep_original=True)
        self.status("Laplacian")
    
    def do_sobel(self):
        if not self._check(): return
        self._save()
        self.current_image = edges.sobel(self.current_image)
        self._update_viewers(keep_original=True)
        self.status("Sobel")
    
    # =========================================================================
    # SEGMENTATION
    # =========================================================================
    
    def do_threshold(self):
        if not self._check(): return
        self._save()
        value = self.thresh_slider.value()
        self.current_image = segment.threshold(self.current_image, value)
        self._update_viewers(keep_original=True)
        self.status(f"Threshold {value}")
    
    def do_log_segment(self):
        if not self._check(): return
        self._save()
        self.current_image = segment.log_segmentation(self.current_image)
        self._update_viewers(keep_original=True)
        self.status("LoG Segmentation")
    
    # =========================================================================
    # FREQUENCY
    # =========================================================================
    
    def do_dft(self):
        if not self._check(): return
        dft_img = fourier.compute_dft(self.current_image)
        self.processed_viewer.set_image(dft_img)
        self.status("DFT Spectrum")
    
    def do_lowpass(self):
        if not self._check(): return
        self._save()
        cutoff = self.cutoff_spin.value()
        self.current_image = fourier.apply_lowpass(self.current_image, cutoff)
        self._update_viewers(keep_original=True)
        self.status(f"Low-pass {cutoff}")
    
    def do_highpass(self):
        if not self._check(): return
        self._save()
        cutoff = self.cutoff_spin.value()
        self.current_image = fourier.apply_highpass(self.current_image, cutoff)
        self._update_viewers(keep_original=True)
        self.status(f"High-pass {cutoff}")
    
    # =========================================================================
    # ADVANCED
    # =========================================================================
    
    def do_dct(self):
        if not self._check(): return
        self._save()
        quality = self.quality_slider.value()
        
        # Calculate original size in bytes
        h, w = self.current_image.shape[:2]
        channels = 1 if len(self.current_image.shape) == 2 else self.current_image.shape[2]
        orig_bytes = h * w * channels
        
        self.current_image = compression.dct_compress(self.current_image, quality)
        self._update_viewers(keep_original=True)
        
        # Estimate compressed size (JPEG-style estimation based on quality)
        # Higher quality = larger file, lower quality = smaller file
        compression_ratio = 0.1 + (quality / 100) * 0.4  # 10% to 50% of original
        estimated_bytes = int(orig_bytes * compression_ratio)
        ratio = orig_bytes / max(estimated_bytes, 1)
        
        info = f"DCT Compression (Quality: {quality}%)\n\nOriginal: {orig_bytes:,} bytes\nEstimated: ~{estimated_bytes:,} bytes\nRatio: {ratio:.2f}:1"
        self.compression_info.setText(info)
        QMessageBox.information(self, "DCT Compression Statistics", info)
        self.status(f"DCT Quality {quality}%")
    
    def do_huffman(self):
        if not self._check(): return
        stats = compression.huffman_stats(self.current_image)
        
        # Show in both text area and a message box
        self.compression_info.setText(stats)
        QMessageBox.information(self, "Huffman Compression Statistics", stats)
        self.status("Huffman Stats")
    
    # =========================================================================
    # HELPERS
    # =========================================================================
    
    def _check(self):
        if self.current_image is None:
            QMessageBox.warning(self, "No Image", "Please open an image first.")
            return False
        return True
    
    def _save(self):
        if self.current_image is not None:
            self.history.append(self.current_image.copy())
            if len(self.history) > 20:
                self.history.pop(0)
    
    def _update_viewers(self, keep_original=False):
        if not keep_original and self.original_image is not None:
            self.original_viewer.set_image(self.original_image)
        if self.current_image is not None:
            self.processed_viewer.set_image(self.current_image)
    
    def status(self, msg):
        self.statusBar().showMessage(msg)

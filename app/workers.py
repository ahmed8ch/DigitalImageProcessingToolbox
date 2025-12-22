"""
Workers - Background threads for long-running tasks.
"""

from PySide6.QtCore import QThread, Signal


class OCRWorker(QThread):
    """Background worker for OCR text extraction."""
    finished = Signal(str)
    
    def __init__(self, image):
        super().__init__()
        self.image = image
    
    def run(self):
        try:
            # Try to import paddleocr (optional dependency)
            from paddleocr import PaddleOCR
            import tempfile
            import cv2
            import os
            
            # Initialize OCR
            ocr = PaddleOCR(use_angle_cls=True, lang='ar')
            
            # Save temp file
            with tempfile.NamedTemporaryFile(suffix='.png', delete=False) as f:
                temp_path = f.name
                cv2.imwrite(temp_path, self.image)
            
            # Run OCR
            results = ocr.predict(temp_path)
            os.unlink(temp_path)
            
            # Extract text
            lines = []
            for res in results:
                if hasattr(res, 'json') and res.json:
                    data = res.json.get('res', {})
                    texts = data.get('rec_texts', [])
                    lines.extend([t for t in texts if t.strip()])
            
            self.finished.emit('\n'.join(lines) if lines else "No text found.")
            
        except ImportError:
            self.finished.emit("OCR not available. Install: pip install paddleocr paddlepaddle")
        except Exception as e:
            self.finished.emit(f"Error: {str(e)}")

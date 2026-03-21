"""This module contains image data model. It ensures that the image is a valid input for OCR system.

Why? Because the classical OCR Tools like Tesseract works on images. That means we need to be sure that the provided input is an image.
And also makes it easier to maintain and update the data into db.
"""

from typing import Dict, List, Optional
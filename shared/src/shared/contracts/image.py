"""
This module contains the Pydantic model for internal contract - Image.

Image is a contract for any data type that will be processed by the OCR system.
Any page processed from the document at the moment of handof to the OCR service should be the image.
Image model can be part of a document or part of the content (like images inside a PDF document like diagrams) 
"""

import uuid
from datetime import datetime
from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field

class SourceType(Enum):
    """Image Helper for seting the source of the documents."""
    DIRECT = "direct"
    DOCUMENT = "document"

class Image(BaseModel):
    """The main representation of a image that will be extended during processing.
    This is also a contract shared between services"""
    id: uuid.uuid4 = Field(default_factory=uuid.uuid4) #primary key, auto generated UUID
    path: str # Path to the document (StorageService module)
    filename: str # Name of the file
    size_kb: float # Size in KiloBytes 
    uploaded_at: datetime # Timestamp 
    source_type: SourceType # Upload source (document or image) checks if an image is a perat of document
    document_id: Optional[int] = None #Foreign key to Document model (if comes from document)
"""
This module contains the Pydantic model for internal contract - Document.

Image is a contract for any data type that will be processed by the OCR system.
Any page processed from the document at the moment of handof to the OCR service should be the image.
Image model can be part of a document or part of the content (like images inside a PDF document like diagrams) 
"""

from pydantic import BaseModel, Field
from datetime import datetime
from enum import Enum
from typing import Optional
import uuid

class UploadSource(Enum):
    """Docment Helper for setting the source of the documents."""
    LOCAL = "local"
    WEB = "web"

class Document(BaseModel):
    """The main representation of a document that will be extended during processing.
    This is also a contract shared between services"""
    id: uuid.uuid4 = Field(default_factory=uuid.uuid4) # Primary key, auto generated UUID
    path: str # Path to the document (StorageService module)
    file_name: str #Name of the file
    file_type: str # Type of the file (e.g., PDF, DOCX)
    size_kb: float # Size in kilobytes
    uploaded_at: datetime # Timestamp 
    num_pages: int # Number of pages in document
    upload_source: UploadSource # Upload source local system or url TODO: Create a check bellow to check if the path is storage like or uri like
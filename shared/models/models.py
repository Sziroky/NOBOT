"""
This module contains the Pydantic model for internal contracts to standarize communications in the system: 
[service <-> sevice]  - contracts for services to exchange and pipe the data between them.
[service <-> db]. - contract between database to update the data.
"""

from pydantic import BaseModel, Field
from datetime import datetime
from enum import Enum
from typing import Optional
import uuid

# Helpers
class UploadSource(Enum):
    """Docment Helper for setting the source of the documents."""
    LOCAL = "local"
    WEB = "web"
class SourceType(Enum):
    """Image Helper for seting the source of the documents."""
    DIRECT = "direct"
    DOCUMENT = "document"

# Main Models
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

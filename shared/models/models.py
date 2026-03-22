"""This module contains the Pydantic model for internal contracts to standarize communications in the system [service <-> sevice] [service <-> db]."""

from pydantic import BaseModel
from datetime import datetime
from enum import Enum
from typing import Optional
# from utils.validators import validate_file_type
 


# Helper Models
class UploadSource(Enum):
    LOCAL = "local"
    WEB = "web"

class SourceType(Enum):
    DIRECT = "direct"
    DOCUMENT = "document"

# Main Models
class Document(BaseModel):
    """Document model - table documents"""
    id: int
    path: str
    file_name: str
    file_type: str
    size_mb: float
    uploaded_at: datetime
    num_pages: int
    upload_source: UploadSource

class Image(BaseModel):
    """Image model - table images"""
    id: int
    path: str
    filename: str
    size_mb: float
    uploaded_at: datetime
    source_type: SourceType
    document_id: Optional[int] = None
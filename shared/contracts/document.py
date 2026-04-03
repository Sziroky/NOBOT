"""
This module contains the Pydantic model for internal contract - Document.

Image is a contract for any data type that will be processed by the OCR system.
Any page processed from the document at the moment of handof to the OCR service should be the image.
Image model can be part of a document or part of the content (like images inside a PDF document like diagrams) 
"""

from pydantic import BaseModel, Field, model_validator
from datetime import datetime
from enum import Enum
from typing import Optional
import uuid
import re
import os

class UploadSource(Enum):
    """Docment Helper for setting the source of the documents."""
    LOCAL = "local"
    WEB = "web"
    
class Document(BaseModel):
    """The main representation of a document that will be extended during processing.
    This is also a contract shared between services"""
    id: uuid.UUID = Field(default_factory=uuid.uuid4) # Primary key, auto generated UUID
    file_path: str = Field(..., description="Absolute path to the PDF file.")
     # Path to the document (StorageService module)
    name: Optional[str] = Field(None, description="The display name of the document.")
    size_kb: Optional[int] = Field(None, description="File size in kilobytes.")
    pages: Optional[int] = Field(None, description="Total page count, populated when file is opened.")
    upload_source: Optional[UploadSource] = Field(None, description="Source of the document.") # Upload source local system or url

    @model_validator(mode='before')
    @classmethod
    def determine_upload_source(cls, data: dict) -> dict:
        path = data.get("file_path", "")
        
        #Regular Expresion that can check if the source comes from web
        web_pattern = r"^(https?://|www\.)"

        if re.match(web_pattern, path):
            data["upload_source"] = UploadSource.WEB
        else:
            data["upload_source"] = UploadSource.LOCAL
            if not data.get("name"):
                # If no name is provided, use the file name
                data["name"] = os.path.splitext(os.path.basename(path))[0]
            if os.path.exists(path) and "size_kb" not in data:
                # If the file exists, calculate its size in KB
                data["size_kb"] = os.path.getsize(path) // 1024
        return data
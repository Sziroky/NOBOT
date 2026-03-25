"""Module for the inbound contract.
Manages & Checks any incoming data.
"""
from pydantic import BaseModel, Field, model_validator
from typing import Optional
from datetime import datetime
from enum import Enum
import os

# Helper
class FileCategory(Enum):
    """Enum for the category of files. (Based on provided Path)"""
    DOCUMENT = "document"
    IMAGE = "image"
    FOLDER = "folder"
    UNKNOWN = "unknown"



class UserInput(BaseModel):
    """Class to represent the User Input data contract.
    Used to validate incoming data.
    """
    input_path: str = Field(
        ..., # Required
        min_length=5,
        max_length=500,
        description="Path to the file or folder (planned) in local system or web url (Planned!)"
        )
    request_send_at: datetime = Field(
        default_factory=datetime.now,
        description="date and time of user interaction."
        )
    file_category: Optional[FileCategory] = Field(
        None,
        description="Category of the file. This is crucial for correct processing"
    ) 

    @model_validator(mode='after')
    def check_path(self) -> 'UserInput':
        """Function to validate the User input and categorize it into: FOLDER, DOCUMENT, IMAGE or UNKNOWN."""
        # Check if it is a file
        pth = self.input_path
        if os.path.isdir(pth):
            self.file_category = FileCategory.FOLDER
        elif os.path.isfile(pth):
            ext = os.path.splitext(self.input_path)[1][1:]
            if ext.lower() == "pdf":
                self.file_category = FileCategory.DOCUMENT
            elif ext.lower() in ["jpg", "png"]:
                self.file_category = FileCategory.IMAGE
            else:
                raise ValueError("Invalid file type. Allowed types are pdf, jpg, png")
        else:
            raise ValueError(f"Input path {pth} does not exist")
        return self
    
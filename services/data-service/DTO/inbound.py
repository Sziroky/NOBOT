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

class AllowedFormats(Enum):
    """Enum for allowed formats. Can be extended in future to allow different types."""
    PDF = "pdf"
    PNG =  "png"
    JPG = "jpg"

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
    file_name: Optional[str] = Field(
        None,
        description="Name of the file extracted automatically from the path. Fallback to unknown"
    )
    file_format: Optional[AllowedFormats] = Field(
        ...,
        None,
        description="Format of the file. This is crucial for correct processing"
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
                self.file_format = ext.lower()
                try:
                    self.file_name = os.path.basename(pth)[:-4] #TODO: Clean better with regex or different operation - just to be more elegant and do not crash on webp
                except:
                    pass
            elif ext.lower() in ["jpg", "png"]:
                self.file_category = FileCategory.IMAGE
                self.file_format = ext.lower()
                try:
                    self.file_name = os.path.basename(pth)[:-4] #TODO: Clean better with regex or different operation - just to be more elegant and do not crash on webp
                except:
                    pass
            else:
                raise ValueError("Invalid file type. Allowed types are pdf, jpg, png")
        else:
            raise ValueError(f"Input path {pth} does not exist")
        return self
    
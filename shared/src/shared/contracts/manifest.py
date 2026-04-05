"""Module for the inbound contract.
Manages & Checks any incoming data.
"""

from datetime import datetime
from enum import Enum
from pathlib import Path
from typing import Optional

from pydantic import BaseModel, Field, model_validator

from shared.utils.path_utils import resolve_project_path


class FileCategory(str, Enum):
    DOCUMENT = "document"
    IMAGE = "image"
    FOLDER = "folder"
    UNKNOWN = "unknown"


class AllowedFormats(str, Enum):
    PDF = "pdf"
    PNG = "png"
    JPG = "jpg"
    JPEG = "jpeg"


class InputManifest(BaseModel):
    """
    Class to represent the input manifest from YAML file.
    This maps and validate what acually will be use dby the system.
    There is also an user_id that will receive a specific user data like its Chrome profile.
    """

    config_path: str = Field(
        default="configs/respo_recipies.yaml",
        description="Path to the configuration YAML file. Yet default for demo purposes.",
    )
    user_id: str = Field(
        default="system_user", description="User ID for the data processing. (planned)"
    )
    created_at: datetime = Field(default_factory=datetime.now)
    input_path: Optional[str] = Field(
        None,
        min_length=1,
        max_length=500,
        description="Path to the input file red from configuration YAML",
    )
    # Auto incremented fields based on input path
    file_category: FileCategory = FileCategory.UNKNOWN
    file_format: Optional[AllowedFormats] = None
    file_name: Optional[str] = None

    @model_validator(mode="after")
    def validate_config(self) -> "InputManifest":
        """"""
        # YAML config file check
        self.config_path = str(resolve_project_path(self.config_path))
        if not Path(self.config_path).exists():
            raise ValueError(
                f"CRITICAL ERROR: The configuration file does not exist at the specified location: {self.config_path}"
            )
        return self

    def prepare(self, source: str) -> "InputManifest":
        """Method to parse config to the manifest object."""
        # Auto-detect the category from YAML source parameter.
        path_obj = Path(resolve_project_path(source))

        # Check if exists
        if not path_obj.exists():
            raise ValueError(f"Path does not exist: {source}")
        self.input_path = str(resolve_project_path(source))
        # Check if it is a directory
        if path_obj.is_dir():
            self.file_category = FileCategory.FOLDER
            self.file_name = path_obj.name
            return self

        # Recognize file name, format & category.
        ext = path_obj.suffix.lower().replace(".", "")
        self.file_name = path_obj.stem

        try:
            matched_format = AllowedFormats(ext)
            self.file_format = matched_format

            if matched_format == AllowedFormats.PDF:
                self.file_category = FileCategory.DOCUMENT
            else:
                # Anything else treated as Image since the allowed types are DOcument or Image format now
                self.file_category = FileCategory.IMAGE

        except ValueError:
            # if the extension is not in AllowedFormats, then it's an error.
            raise ValueError(
                f"File of type '{ext}' is not supported."
                f"Allowed types: {[f.value for f in AllowedFormats]}"
            )

        return self

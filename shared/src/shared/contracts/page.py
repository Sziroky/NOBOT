from __future__ import annotations

import uuid
from typing import TYPE_CHECKING, List, Tuple

from pydantic import BaseModel, Field

if TYPE_CHECKING:
    import fitz


class Page(BaseModel):
    """Contract for a page. This is used to manage and store page information extracted during processing."""

    id: uuid.UUID = Field(
        default_factory=uuid.uuid4, description="Unique identifier for the page."
    )
    doc_id: uuid.UUID = Field(
        ...,
        description="Foregein key to document from which the page has been extracted.",
    )
    doc_name: str = Field(
        ..., description="Name of the document from which the page has been."
    )
    page: int = Field(description="Page number of the document.")
    width: int = Field(description="Width of the page in PX")
    height: int = Field(description="Height of the page in PX")
    sliced: bool = Field(default=False, description="Was the page cropped into parts?")
    num_roi: int = Field(
        description="How many of the regions of interest (ROI) were detected on this page."
    )
    roi_coord: List[List[float]] = Field(
        description="Coordinates of the regions of interest (ROI) detected."
    )
    nested_images: bool = Field(
        default=False, description="Does the page have nested images?"
    )
    nimg_coord: List[List[float]] = Field(description="Coordinates of the nested image")

    @staticmethod
    def get_dimensions(page: fitz.Page) -> Tuple[float, float]:
        """Calculate width and height of the page."""
        # Implement logic
        rect = page.rect
        return rect.width, rect.height

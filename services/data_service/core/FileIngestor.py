import os
import yaml
from typing import Optional, Generator
import fitz
from shared.contracts.config import AppConfig
from shared.contracts.document import Document
from shared.contracts.image import Image
from shared.contracts.manifest import InputManifest, AllowedFormats

class FileIngestor:

    """Class to represent the storage system."""
    def __init__(self,manifest: InputManifest):
        """Initialize the storage system with a configuration file."""
        self.input = manifest.input_path
        # self.output_path = manifest.output #TODO: output in manifest

    def _is_allowed(self, filename: str) -> bool:
        """Helper to check if file extension is in AllowedFormats."""
        ext = os.path.splitext(filename)[1].lower().replace(".", "")
        return ext in [f.value for f in AllowedFormats]
    
    # Read file path/s generator
    def _discover_files(self) -> Generator[str, None, None]:
        """Iterates over given path and yields the path to the file.

        RETURNS:
            Generator: process one file at a time to not clog memory with pdf's.
        """
        if os.path.isfile(self.input):
            if self._is_allowed(self.input):
                yield self.input

        elif os.path.isdir(self.input):
            for root, _, files in os.walk(self.input):
                for file in files:
                    if self._is_allowed(file):
                        yield os.path.join(root,file) 
        
        else:
            raise ValueError(f"Invalid source path: {self.input}")

    def determine_model(self) -> Generator[ Document | Image, None, None]:
        """Based on yielded generator this determine either Document or Image object"""
        for file in self._discover_files():
            if file.endswith(".pdf"):
                yield Document(file_path=file)
            else:
                pass
                # yield Image(path=file) #TODO: Complete the image model. 
    
    def read_file(self, obj: Document | Image) -> fitz.Document:
        """Reads and yields the actual bytes of the file using fitz(PyMuPDF)."""
        if not os.path.exists(obj.file_path):
            raise FileNotFoundError(f"The file path do not exists: {obj.file_path}")
        
        if isinstance(obj,Document):    
            pdf = fitz.open(obj.file_path)
            obj.pages = pdf.page_count
            return pdf
        if isinstance(obj,Image):    
            pass


    def __enter__(self):
        """Context manager for reading the context of the file and returning the data as a string or bytes."""
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        """Context manager for cleaning the Temp folder. """
        pass


if __name__=="__main__":
    pass

import os
import yaml
from typing import Optional, Generator
import fitz
#TODO: Include the FileCategory. Detect the file/folder here. 

class StorageSystem:
    """Class to represent the storage system."""
    def __init__(self,config_file):
        """Initialize the storage system with a configuration file."""
        self.config = self.read_configuration(config_file)
        self.source_path = self.config.get('storage', {}).get('source')
        self.output_path = self.config.get('storage', {}).get('output')
        self.temp_path = os.path.join(self.output_path,'temp')

    @classmethod
    def read_configuration(cls, config_file: str) -> dict:
        """Reads the configuration YAML file and sets up the class attributes."""
        with open(config_file, 'r') as file:
            cfg = yaml.safe_load(file)
        return cfg

    def read_files(self) -> Generator[str, None, None]:
        """Loads the file into memory from path. Handles dirs and files respectively.
        RETURNS:
            Generator: process one file at a time to not clog memory with pdf's.
        """
        if os.path.isfile(self.source_path):
            yield self.source_path
        elif os.path.isdir(self.source_path):
            for root, _, files in os.walk(self.source_path):
                for file in files:
                    yield os.path.join(root, file)
        else:
            raise ValueError(f"Invalid source path: {self.source_path}")

    def write_file_local(self, path: str, data: bytes) -> None:
        """Writes the data to a local filesystem."""
        with open(path, 'wb') as file:
            file.write(data)

    def store_temp_local(self, path: str, data: bytes) -> None:
        """Writes the data to a temporary location on the local filesystem."""
        if not os.path.exists(self.temp_path):
            os.makedirs(self.temp_path)
        temp_file_path = os.path.join(self.temp_path, os.path.basename(path))
        with open(temp_file_path, 'wb') as file:
            file.write(data)

    @staticmethod
    def get_size(path: str) -> int:
        """Returns the size of the file or directory in kilobytes."""
        return os.path.getsize(path) // 1024

    @staticmethod
    def get_pages(path: str) -> Optional[int]:
        """Returns the number of pages in a document if it is a PDF, otherwise returns None."""
        if path.endswith('.pdf'):
            doc = fitz.open(path)
            return doc.page_count
        return None

    def __enter__(self):
        """Context manager for reading the context of the file and returning the data as a string or bytes."""
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        """Context manager for cleaning the Temp folder. """
        if os.path.exists(self.temp_path):
            for root, _, files in os.walk(self.temp_path, topdown=False):
                for name in files:
                    os.remove(os.path.join(root, name))
                os.rmdir(root)
        else:
            pass


if __name__=="__main__":
    with StorageSystem('configs/respo_recipies.yaml') as storage:
        for file_path in storage.read_files():
            if file_path.endswith('.pdf'):
                pages = storage.get_pages(file_path)
                size = storage.get_size(file_path)
                print(f"File: {file_path} -- Size: {size} kB -- Pages: {pages}")

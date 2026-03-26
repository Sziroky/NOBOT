import os
import yaml
from typing import Optional, Generator
import PyPDF2
from sqlalchemy import create_engine, Column, Integer, String, LargeBinary, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

Base = declarative_base()

class IntermediateResult(Base):
    __tablename__ = 'intermediate_results'
    id = Column(Integer, primary_key=True)
    file_path = Column(String, unique=True)
    data = Column(LargeBinary)
    processed = Column(Boolean, default=False)

class StorageSystem:
    """Class to represent the storage system."""
    def __init__(self, config_file: str):
        """Initialize the storage system with a configuration file."""
        self.config = self.read_configuration(config_file)
        self.source_path = self.config.get('source')
        self.output_path = self.config.get('output')
        self.temp_path = self.config.get('temp')

    @classmethod
    def read_configuration(cls, config_file: str) -> dict:
        """Reads the configuration YAML file and sets up the class attributes."""
        with open(config_file, 'r') as file:
            cfg = yaml.safe_load(file)
        return cfg

    def read_files(self) -> Generator[str, None, None]:
        """Generates paths to files in the source directory."""
        for root, _, files in os.walk(self.source_path):
            for file in files:
                yield os.path.join(root, file)

    def write_file_local(self, path: str, data: bytes) -> None:
        """Writes the data to a local filesystem."""
        with open(path, 'wb') as file:
            file.write(data)

    def store_temp_local(self, path: str, data: bytes) -> None:
        """Writes the data to a temporary location on the local filesystem."""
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
            with open(path, 'rb') as file:
                reader = PyPDF2.PdfFileReader(file)
                return reader.numPages
        return None

    def __enter__(self):
        """Context manager for reading the context of the file and returning the data as a string or bytes."""
        self.engine = create_engine('sqlite:///temp_results.db')
        Base.metadata.create_all(self.engine)
        self.Session = sessionmaker(bind=self.engine)
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        """Context manager for cleaning the Temp folder. """
        if os.path.exists(self.temp_path):
            for root, _, files in os.walk(self.temp_path, topdown=False):
                for name in files:
                    os.remove(os.path.join(root, name))
                os.rmdir(root)

    def store_intermediate_result(self, file_path: str, data: bytes) -> None:
        """Stores intermediate results in the database."""
        session = self.Session()
        result = IntermediateResult(file_path=file_path, data=data)
        session.add(result)
        session.commit()

    def get_intermediate_result(self, file_path: str) -> Optional[bytes]:
        """Retrieves intermediate results from the database."""
        session = self.Session()
        result = session.query(IntermediateResult).filter_by(file_path=file_path).first()
        if result:
            return result.data
        return None

# Example usage with a with statement
with StorageSystem('configs/respo_recipies.yaml') as storage:
    for file_path in storage.read_files():
        if file_path.endswith('.pdf'):
            pages = storage.get_pages(file_path)
            print(f"File: {file_path}, Pages: {pages}")

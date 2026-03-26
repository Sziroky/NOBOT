"""Module for handling storage operations. 
This module is responsible for reading and writing the assets.

Either it comes from local file system, cloud, BOT ths module is to handle any of this.
"""

class StorageSystem:
    """Class to represent the storage system."""
    def __init__(self,config_file):
        """Initialize the storage system with a configuration file."""
        self.config_file = config_file
        self.source = None
        self.output = None
        self.temp = None

    @classmethod
    def read_configuration(self):
        """Reads the configuration YAML file and sets up the the class attributes
        """
        cfg = self.config #TODO: Implement logic to read config file - YAML
        return


    def read_file_local(path):
        """Reads the file from local filesystem into the memory
        """
        return
    
    def write_file_local(self,path,data):
        """Writes the data to a local filesystem."""
        return

    def store_temp_local(self, path, data):
        """Writes the data to a temporary location on the local filesystem."""
        return
    
    @staticmethod
    def get_size(path):
        """Returns the size of the file or directory in kilobytes."""
        return
    
    @staticmethod
    def get_pages(path):
        """Returns the number of pages in a document if it is a PDF, otherwise returns None."""
        return

    def __enter__(self):
        """Context manager for reading the context of the file and returning the data as a string or bytes."""
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        """Context manager for cleaning the Temp folder. """
        pass

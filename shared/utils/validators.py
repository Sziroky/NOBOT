"""Module for data validation functions."""
import os
from typing import Optional

def validate_file_type(file_path:str, allowed_types: Optional[list] = ['pdf', 'jpg', 'png']) -> bool:
    """Validates a file against allowed types
    ARGS:
        file_path:str = path to file.
        allowed_types:Optional[list] = list of allowed file extensions.
    RETURNS:
        bool: True if file is valid, False otherwise.
        """
    if os.path.isfile(file_path):
        if os.path.splitext(file_path)[1][1:] in allowed_types:
            return True
        else:
            raise ValueError(f'Invalid file type. Allowed types are {allowed_types}')
    else:
        raise FileNotFoundError(f'File not found: {file_path}')


if __name__=='__main__':
    print('File launched directly')
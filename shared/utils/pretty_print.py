import datetime
from uuid import UUID
from enum import Enum

def pretty_print(data_obj, title="OBJECT DETAILS"):
    """
    Prints dict or pydantic object in preety way.
    """
    items = data_obj.__dict__ if hasattr(data_obj, '__dict__') else data_obj
    
    separator = "-" * 60
    print(f"\n{separator}")
    print(f" {title.upper()} ".center(60, "="))
    print(separator)

    for key, value in items.items():
        # Data Format
        if isinstance(value, datetime.datetime):
            formatted_val = value.strftime("%Y-%m-%d %H:%M:%S")
        # Enum Format
        elif isinstance(value, Enum):
            formatted_val = f"{value.name} ({value.value})"
        # UUID
        elif isinstance(value, UUID):
            formatted_val = str(value)
        # Path Format: "/" -> "\\" (only Windows)
        elif isinstance(value, str) and ":\\" in value:
            formatted_val = value.replace("\\\\", "\\")
        else:
            formatted_val = value

        print(f"{key:<15} : {formatted_val}")

    print(f"{separator}\n")
from shared.contracts.config import AppConfig
from shared.contracts.document import Document
from shared.contracts.image import Image, SourceType
from services.data_service.core import FileIngestor


def run_orchestration(config_data: str):
    #1. Read config file
    config = AppConfig
        
    #3. Process the file according to config file
    #4. Save the document to storage system
    #5. Initialize the image object 
    #6. Save results to database 
    

if __name__ == "__main__":
    CONFIG_FILE='configs/respo_recipies.yaml'
    run_orchestration(CONFIG_FILE)
    
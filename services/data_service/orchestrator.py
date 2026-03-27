from services.data_service.dto.inbound import UserInput, FileCategory
from shared.contracts.document import Document
from shared.contracts.image import Image, SourceType
from services.data_service.core.StorageService import StorageSystem #TODO: Change this name!

CONFIG_FILE='configs/respo_recipies.yaml'

def run_orchestration(config_data: str):
    #1. Initialize StorageSystem read config file
    with StorageSystem(config_data) as storage:
        #2. Initialize the INbound Contract.
        parsed_data = UserInput(input_path=storage.source_path) 
        #TODO: Overengineering get rid of this model move the logic to StorageService leave the model but for different sources than YAML file.
        #Adjust the logic based on the file type.
        if parsed_data.file_category == FileCategory.DOCUMENT:
            #Read File
            document = Document(path=parsed_data.input_path,
                                file_name=parsed_data.file_name,
                                file_type=parsed_data.file_category,
                                uploaded_at=parsed_data.request_send_at,
                                size_kb=storage.get_size(parsed_data.input_path),
                                num_pages=storage.get_pages(parsed_data.input_path)
                                    )
            print(document)
        elif parsed_data.file_category == FileCategory.IMAGE:
            print("Image category")
        
        elif parsed_data.file_category == FileCategory.FOLDER:
            #Read Files
            print("Folder category")
         
    #3. Process the file according to config file
    #4. Save the document to storage system
    #5. Initialize the image object 
    #6. Save results to database 
    

if __name__ == "__main__":
    run_orchestration(CONFIG_FILE)
    
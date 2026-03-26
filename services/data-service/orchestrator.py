from dto.inbound import UserInput, FileCategory
from shared.contracts.document import Document
from shared.contracts.image import Image, SourceType


def handle_user_input(raw_data: dict):
    parsed_data = UserInput(**raw_data)  # This will raise an error if the data is not valid according to the schema.
    print(parsed_data.input_path)
    if parsed_data.file_category == FileCategory.DOCUMENT:
        document = Document(path=parsed_data.file_category,
                            file_name=parsed_data.file_name,
                            file_type=parsed_data.file_type,
                            uploaded_at=parsed_data.request_send_at,
                            


                                )
        print("Document category")
        print(parsed_data.input_path)
        #create the DOCUMENT contract
    elif parsed_data.file_category == FileCategory.IMAGE:
        print("Image category")

if __name__ == "__main__":
    api_respone = {"input_path":r"D:\PortfolioProjects\data\raw\RespoPDF\dieta(2).pdf"}
    handle_user_input(api_respone)
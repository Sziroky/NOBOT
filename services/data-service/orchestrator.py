from dto.inbound import UserInput, FileCategory

def handle_user_input(raw_data: dict):
    parsed_data = UserInput(**raw_data)  # This will raise an error if the data is not valid according to the schema.
    print(parsed_data.input_path)
    if parsed_data.file_category == FileCategory.DOCUMENT:
        print("Document category")
    elif parsed_data.file_category == FileCategory.IMAGE:
        print("Image category")

if __name__ == "__main__":
    api_respone = {"input_path":r"D:\PortfolioProjects\data\raw\RespoPDF\dieta(2).pdf"}
    handle_user_input(api_respone)
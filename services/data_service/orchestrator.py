from shared.contracts.manifest import InputManifest
from shared.contracts.config import AppConfig
from shared.contracts.document import Document
from shared.contracts.image import Image, SourceType
from shared.utils.pretty_print import pretty_print
from services.data_service.core.FileIngestor import FileIngestor


def run_orchestration(config_data: str):
    #0 Read Manifest
    manifest = InputManifest()
    #1. Read config file
    config = AppConfig.from_yaml(config_data)
    #2. Parse the source to manifest and validate files or folder
    manifest = manifest.prepare(config.source)
    #3. Parse this to FileIngestor and decide the appropiate loading startegy
    with FileIngestor(manifest=manifest) as ingestor:
        for doc_model in ingestor.determine_model():
            pretty_print(doc_model)
           
    

if __name__ == "__main__":
    CONFIG_FILE='configs/respo_recipies.yaml'
    run_orchestration(CONFIG_FILE)
    
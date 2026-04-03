from core import FileIngestor

from shared import AppConfig, InputManifest, pretty_print


def run_orchestration(config_data: str):
    # 0 Read Manifest
    manifest = InputManifest()
    # 1. Read config file
    config = AppConfig.from_yaml(config_data)
    # 2. Parse the source to manifest and validate files or folder
    manifest = manifest.prepare(config.source)
    # 3. Parse this to FileIngestor and decide the appropiate loading startegy
    with FileIngestor(manifest=manifest) as ingestor:
        for doc_model in ingestor.determine_model():
            pretty_print(doc_model)


if __name__ == "__main__":
    CONFIG_FILE = "/home/pedroancho/projects/Portfolio/configs/respo_recipies.yaml"
    run_orchestration(CONFIG_FILE)

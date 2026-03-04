import os
import sys
import pandas as pd
from src.logger import get_logger
from src.custom_exception import CustomException
from utils.common_functions import read_yaml
from config.paths_config import RAW_DIR, CONFIG_PATH

logger = get_logger(__name__)


class DataIngestion:
    def __init__(self, config):
        self.config = config["data_ingestion"]
        self.local_data_path = self.config["local_data_path"]
        self.files_names = self.config["files_names"]

        # Create artifacts/raw if not exists
        os.makedirs(RAW_DIR, exist_ok=True)

        logger.info("Data Ingestion Started")

    def load_local_files(self):
        try:
            for file_name in self.files_names:

                # Source path (data folder in project root)
                source_path = os.path.join(self.local_data_path, file_name)

                # Destination path (artifacts/raw)
                destination_path = os.path.join(RAW_DIR, file_name)

                logger.info(f"Reading from: {source_path}")

                if not os.path.exists(source_path):
                    raise FileNotFoundError(f"{source_path} not found!")

                # Handle large file
                if file_name == "animelist.csv":
                    df = pd.read_csv(source_path, nrows=5_000_000)
                    df.to_csv(destination_path, index=False)
                    logger.info("Saved only first 5M rows for animelist.csv")

                else:
                    df = pd.read_csv(source_path)
                    df.to_csv(destination_path, index=False)
                    logger.info(f"{file_name} copied successfully")

        except Exception as e:
            logger.error("Error during Data Ingestion")
            raise CustomException(e, sys)

    def run(self):
        try:
            logger.info("Starting Data Ingestion Process...")
            self.load_local_files()
            logger.info("Data Ingestion Completed")
        except CustomException as ce:
            logger.error(f"CustomException: {str(ce)}")


if __name__ == "__main__":
    config = read_yaml(CONFIG_PATH)
    obj = DataIngestion(config)
    obj.run()

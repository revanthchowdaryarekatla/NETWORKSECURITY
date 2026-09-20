from networksecurity.components.data_ingestion import DataIngestion
from networksecurity.components.data_validation import DataValidation
from networksecurity.components.data_transformation import DataTransformation
from networksecurity.exception.exception import NetworkSecurityException
from networksecurity.logging.logger import logging
from networksecurity.entity.config_entity import DataIngestionConfig,DataValidationConfig,DataTransformationConfig
from networksecurity.entity.config_entity import TrainingPipelineConfig
import sys

if __name__=="__main__":
    try:
        trainingpipelineconfig=TrainingPipelineConfig()
        dataingestionconfig=DataIngestionConfig(trainingpipelineconfig)
        dataingestion=DataIngestion(dataingestionconfig)
        logging.info("initiate the data ingestion")
        dataingestionartifact=dataingestion.initiate_data_ingestion()
        logging.info("Data initiation completed")
        print(dataingestionartifact)
        datavalidationconfig=DataValidationConfig(trainingpipelineconfig)
        datavalidation=DataValidation(dataingestionartifact,datavalidationconfig)
        logging.info("initiate the data validation")
        datavalidationartifact=datavalidation.initiate_data_validation()
        logging.info("data validation completed")
        print(datavalidationartifact)
        datatransformationconfig=DataTransformationConfig(trainingpipelineconfig)
        logging.info("Data transformation started")
        datatransformation=DataTransformation(datavalidationartifact,datatransformationconfig)
        datatransformationartifact=datatransformation.initiate_data_transformation()
        logging.info("Data transformation completed")
        print(datatransformationartifact)


    except Exception as e:
        raise NetworkSecurityException(e,sys)
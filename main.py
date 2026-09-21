from networksecurity.components.data_ingestion import DataIngestion
from networksecurity.components.data_validation import DataValidation
from networksecurity.components.data_transformation import DataTransformation
from networksecurity.components.model_trainer import ModelTrainer
from networksecurity.exception.exception import NetworkSecurityException
from networksecurity.logging.logger import logging
from networksecurity.entity.config_entity import DataIngestionConfig,DataValidationConfig,DataTransformationConfig,ModelTrainerConfig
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

        logging.info("Model Training started")
        model_trainer_config=ModelTrainerConfig(trainingpipelineconfig)
        model_trainer=ModelTrainer(model_trainer_config=model_trainer_config,data_transformation_artifact=datatransformationartifact)
        model_trainer_artifact=model_trainer.initiate_model_trainer()
        logging.info("model training artifact created")


    except Exception as e:
        raise NetworkSecurityException(e,sys)
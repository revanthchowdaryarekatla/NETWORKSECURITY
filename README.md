# Network Security - Phishing Detection

An end-to-end **Machine Learning project for phishing website detection** built with Python. The project implements a complete ML pipeline covering data ingestion, validation, dataset drift detection, preprocessing, model training, experiment tracking, model persistence, and prediction through a **FastAPI** web service.

## 🚀 Project Overview

The goal of this project is to classify URLs/websites based on extracted security-related features and predict whether they represent a phishing website.

The project follows a modular ML pipeline architecture rather than keeping all training logic in a single notebook or script.

### Main workflow

```text
Dataset
   │
   ▼
Data Ingestion
   │
   ▼
Data Validation
   │
   ├── Column validation
   └── Dataset drift detection
   │
   ▼
Data Transformation
   │
   └── KNN Imputation
   │
   ▼
Model Training
   │
   ├── Random Forest
   ├── Decision Tree
   ├── Gradient Boosting
   ├── Logistic Regression
   └── AdaBoost
   │
   ▼
Model Evaluation
   │
   ├── F1 Score
   ├── Precision
   └── Recall
   │
   ▼
Saved Model
   │
   ▼
FastAPI Prediction API
```

## ✨ Features

- End-to-end machine learning training pipeline
- Data ingestion from the project dataset and MongoDB
- Train/test data splitting
- Schema-based data validation
- Dataset drift detection using the **Kolmogorov-Smirnov (KS) test**
- Missing-value handling using **KNNImputer**
- Multiple classification algorithms
- Model comparison and selection
- F1 score, precision, and recall evaluation
- MLflow experiment tracking
- Persistent preprocessing and model objects
- FastAPI REST endpoints for training and prediction
- CSV upload based prediction
- HTML table response for prediction results
- Custom logging and exception handling
- Configurable training artifacts
- Python package structure using `setup.py`

## 🛠️ Tech Stack

### Programming Language
- Python

### Data Science / Machine Learning
- NumPy
- Pandas
- Scikit-learn
- SciPy

### Machine Learning Models
- Random Forest Classifier
- Decision Tree Classifier
- Gradient Boosting Classifier
- Logistic Regression
- AdaBoost Classifier

### API / Backend
- FastAPI
- Uvicorn
- Jinja2

### Database
- MongoDB
- PyMongo

### MLOps / Experiment Tracking
- MLflow
- DagsHub

### Utilities
- python-dotenv
- PyYAML
- Dill
- Certifi

## 📁 Project Structure

```text
NETWORKSECURITY/
│
├── app.py                         # FastAPI application
├── main.py                        # Starts the complete training pipeline
├── requirements.txt               # Python dependencies
├── setup.py                       # Package configuration
├── DockerFile                     # Docker configuration file
├── .gitignore
│
├── data_schema/
│   └── schema.yaml                # Dataset schema and feature definitions
│
├── Network_Data/
│   └── phisingData.csv            # Phishing dataset
│
├── networksecurity/
│   ├── components/
│   │   ├── data_ingestion.py
│   │   ├── data_validation.py
│   │   ├── data_transformation.py
│   │   └── model_trainer.py
│   │
│   ├── constants/
│   │   └── training_pipeline/
│   │       └── __init__.py
│   │
│   ├── entity/
│   │   ├── artifact_entity.py
│   │   └── config_entity.py
│   │
│   ├── exception/
│   │   └── exception.py
│   │
│   ├── logging/
│   │   └── logger.py
│   │
│   ├── pipeline/
│   │   ├── training_pipeline.py
│   │   └── batch_prediction.py
│   │
│   └── utils/
│       ├── main_utils/
│       └── ml_utils/
│
├── final_model/
│   ├── model.pkl                  # Trained model
│   └── preprocessor.pkl           # Fitted preprocessing pipeline
│
├── prediction_output/
│   └── output.csv                 # Generated prediction output
│
├── templates/
│   └── table.html                 # Prediction result template
│
└── README.md
```

## 📊 Dataset

The project uses a phishing website dataset containing security-related URL and website characteristics.

The target column is:

```text
Result
```

The schema contains features such as:

- `having_IP_Address`
- `URL_Length`
- `Shortining_Service`
- `having_At_Symbol`
- `double_slash_redirecting`
- `Prefix_Suffix`
- `having_Sub_Domain`
- `SSLfinal_State`
- `Domain_registeration_length`
- `Favicon`
- `HTTPS_token`
- `Request_URL`
- `URL_of_Anchor`
- `Links_in_tags`
- `SFH`
- `Submitting_to_email`
- `Abnormal_URL`
- `Redirect`
- `on_mouseover`
- `RightClick`
- `popUpWidnow`
- `Iframe`
- `age_of_domain`
- `DNSRecord`
- `web_traffic`
- `Page_Rank`
- `Google_Index`
- `Links_pointing_to_page`
- `Statistical_report`

The complete schema is available in:

```text
data_schema/schema.yaml
```

## 🔄 Machine Learning Pipeline

### 1. Data Ingestion

`DataIngestion` is responsible for obtaining the dataset, maintaining a feature-store copy, and creating training and testing datasets.

The project also uses MongoDB configuration for database-backed ingestion.

### 2. Data Validation

The validation stage:

- Checks the expected number of columns.
- Loads the schema from `data_schema/schema.yaml`.
- Compares training and testing feature distributions.
- Generates a dataset drift report.

Dataset drift is checked using the **KS two-sample test**.

### 3. Data Transformation

The transformation stage:

- Separates input features and the target.
- Handles missing values using `KNNImputer`.
- Fits the preprocessing pipeline on training data.
- Applies the same preprocessing to test data.
- Saves the transformed data and preprocessing object.

The KNN imputer is configured with:

```text
n_neighbors = 3
weights = uniform
```

### 4. Model Training

The project evaluates several classification algorithms:

```text
Random Forest
Decision Tree
Gradient Boosting
Logistic Regression
AdaBoost
```

Hyperparameter combinations are evaluated and the model with the best evaluation score is selected.

### 5. Model Evaluation

The project evaluates the trained classifier using:

- F1 Score
- Precision
- Recall

These metrics are also logged to MLflow.

### 6. Model Persistence

The trained model and preprocessing object are stored for later inference:

```text
final_model/model.pkl
final_model/preprocessor.pkl
```

The `NetworkModel` class combines the preprocessing step and trained model so that new input data can be transformed before prediction.

## 🌐 FastAPI Application

The FastAPI application is defined in:

```text
app.py
```

### Start the API

```bash
uvicorn app:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

FastAPI automatically provides interactive API documentation at:

```text
http://127.0.0.1:8000/docs
```

## 🔌 API Endpoints

### `GET /`

Redirects to the FastAPI Swagger documentation.

### `GET /train`

Starts the complete training pipeline:

```text
Data Ingestion
      ↓
Data Validation
      ↓
Data Transformation
      ↓
Model Training
```

Example:

```bash
curl http://127.0.0.1:8000/train
```

### `POST /predict`

Accepts a CSV file and generates predictions.

The endpoint:

1. Reads the uploaded CSV.
2. Loads the saved preprocessing object.
3. Loads the trained model.
4. Generates predictions.
5. Adds a `predicted_column` to the dataframe.
6. Saves the result to:

```text
prediction_output/output.csv
```

The prediction results are also rendered as an HTML table.

## 💻 Installation

### 1. Clone the repository

```bash
git clone https://github.com/revanthchowdaryarekatla/NETWORKSECURITY.git
cd NETWORKSECURITY
```

### 2. Create a virtual environment

Windows:

```bash
python -m venv venv
```

Activate it:

```bash
venv\Scripts\activate
```

Linux/macOS:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## 🔐 Environment Variables

The application reads configuration from a `.env` file.

Create:

```text
.env
```

and configure the MongoDB connection variable expected by the application:

```env
MONGODB_URL_KEY=your_mongodb_connection_string
```

### Important

Do **not** commit your `.env` file or database credentials to GitHub.

The repository's `.gitignore` already contains:

```text
.env
```

If credentials have ever been committed publicly, rotate them immediately.

## 🧠 Training the Model

You can run the training pipeline directly:

```bash
python main.py
```

The pipeline executes:

```text
Data Ingestion
        ↓
Data Validation
        ↓
Data Transformation
        ↓
Model Training
```

Alternatively, when the API is running:

```text
GET /train
```

can be used to start training.

## 📈 MLflow

The project uses MLflow to track model experiments.

The training process logs:

- F1 Score
- Precision
- Recall
- Trained model

To start the MLflow UI locally, if required:

```bash
mlflow ui
```

Then open:

```text
http://127.0.0.1:5000
```

## 🧪 Making Predictions

Prepare a CSV containing the same input features expected by:

```text
data_schema/schema.yaml
```

Then upload it to:

```text
POST /predict
```

The API returns a table containing the original data together with:

```text
predicted_column
```

## 📝 Error Handling and Logging

The project contains custom modules for:

```text
networksecurity/exception/
networksecurity/logging/
```

Exceptions are wrapped using the custom `NetworkSecurityException`, while application and pipeline events are recorded through the project's logging system.

## 🎯 Project Learning Goals

This project demonstrates practical implementation of:

- Machine Learning pipelines
- Modular Python project architecture
- Data ingestion
- Data validation
- Data drift detection
- Feature preprocessing
- Classification algorithms
- Model evaluation
- Model serialization
- MLflow experiment tracking
- MongoDB integration
- FastAPI deployment
- API-based machine learning inference
- Logging and exception handling
- Reproducible ML workflows

## 🔮 Future Improvements

Possible improvements include:

- Add a frontend for easier CSV upload and prediction.
- Add automated tests with `pytest`.
- Add CI checks through GitHub Actions.
- Add Docker-based deployment.
- Improve model monitoring and drift handling.
- Add automated model retraining.
- Add confusion matrix and ROC-AUC reporting.
- Add API request validation with Pydantic models.
- Add cloud deployment.
- Add authentication and authorization to the prediction API.
- Add a proper production configuration system for database and model paths.

## 👨‍💻 Author

**Revanth Chowdary Arekatla**

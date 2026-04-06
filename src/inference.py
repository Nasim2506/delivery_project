import joblib
import pandas as pd
from src.preprocessing import DeliveryPreprocessor

class ModelService:
    def __init__(self):
        # Загружаем файлы из папки models
        self.model = joblib.load("models/model.pkl")
        self.preprocessor = DeliveryPreprocessor(
            metadata_path="models/metadata.joblib",
            features_path="models/selected_features.json"
        )

    def predict(self, input_data: pd.DataFrame):
        processed_df = self.preprocessor.process(input_data)
        prediction = self.model.predict(processed_df)
        return prediction[0]
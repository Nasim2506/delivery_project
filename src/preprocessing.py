import pandas as pd
import joblib
import json

class DeliveryPreprocessor:
    def __init__(self, metadata_path, features_path):
        # Загружаем справочники медиан 
        self.meta = joblib.load(metadata_path)
        # Загружаем список важных признаков 
        with open(features_path, "r") as f:
            self.important_features = json.load(f)

    def process(self, input_df: pd.DataFrame):
        df = input_df.copy()

        # Извлекаем ключи для поиска в справочниках медиан
        city = df.loc[0, 'restaurant_city']
        dow = int(df.loc[0, 'day_of_week'])
        hr = int(df.loc[0, 'hour'])
        month = int(df.loc[0, 'month'])

        # 2. Заполнение пропусков для TRAFFIC_LEVEL
        if pd.isna(df.loc[0, 'traffic_level']):
            df.loc[0, 'traffic_level'] = self.meta['traffic_medians'].get((city, dow, hr), 0.0)

        # 3. Заполнение пропусков для ПОГОДЫ
        if pd.isna(df.loc[0, 'precip_mm']):
            df.loc[0, 'precip_mm'] = self.meta['precip_medians'].get((city, month), 0.0)
            
        if pd.isna(df.loc[0, 'wind_speed']):
            df.loc[0, 'wind_speed'] = self.meta['wind_medians'].get((city, month), 0.0)

        if pd.isna(df.loc[0, 'temperature']):
            df.loc[0, 'temperature'] = self.meta['temp_medians'].get((city, month), 0.0)

        # Обработка выбросов 
        if df.loc[0, 'distance_km'] < 0.05:
            df.loc[0, 'distance_km'] = 0.05

        # One-Hot Encoding 
        df_encoded = pd.get_dummies(df)

        # Создаем пустую строку с нужными колонками
        final_row = pd.DataFrame(columns=self.important_features)
        
        for col in self.important_features:
            if col in df_encoded.columns:
                final_row.loc[0, col] = df_encoded.loc[0, col]
            else:
                final_row.loc[0, col] = 0

        return final_row.astype(float)
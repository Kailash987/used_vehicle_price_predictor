"""
Prediction Interface Module - Make predictions on new vehicles
"""

import pandas as pd
import numpy as np

class VehiclePricePredictor:
    def __init__(self, model, preprocessor, scaler=None):
        self.model = model
        self.preprocessor = preprocessor
        self.scaler = scaler
        
    def predict_price(self, vehicle_info):
        """Predict price for a single vehicle"""
        # Create a DataFrame with the vehicle info
        vehicle_df = pd.DataFrame([vehicle_info])
        
        # Preprocess the input
        vehicle_processed = vehicle_df.copy()
        
        # Encode categorical variables
        for col, encoder in self.preprocessor.label_encoders.items():
            if col in vehicle_processed.columns:
                try:
                    vehicle_processed[col] = encoder.transform(vehicle_processed[col])
                except ValueError:
                    vehicle_processed[col] = 0
        
        # Create vehicle_age feature
        if 'year' in vehicle_processed.columns:
            vehicle_processed['vehicle_age'] = 2023 - vehicle_processed['year']
        
        # Select features used in training
        feature_cols = [col for col in self.preprocessor.df.columns 
                       if col not in ['price', 'year']]
        
        # Ensure all required features are present
        for col in feature_cols:
            if col not in vehicle_processed.columns:
                vehicle_processed[col] = 0
        
        vehicle_processed = vehicle_processed[feature_cols]
        
        # Scale if necessary
        if self.scaler:
            vehicle_processed = self.scaler.transform(vehicle_processed)
        
        # Make prediction
        predicted_price = self.model.predict(vehicle_processed)[0]
        
        return max(0, predicted_price)
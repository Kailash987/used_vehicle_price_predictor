"""
Data Preprocessing Module - Cleaning and Feature Engineering
"""

import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder

class DataPreprocessor:
    def __init__(self, df):
        self.df = df.copy()
        self.label_encoders = {}
        
    def preprocess(self):
        """Preprocess the vehicle data"""
        # Handle categorical variables
        categorical_cols = ['make', 'model', 'condition', 'fuel_type', 'transmission', 'location']
        
        for col in categorical_cols:
            if col in self.df.columns:
                le = LabelEncoder()
                self.df[col] = le.fit_transform(self.df[col].astype(str))
                self.label_encoders[col] = le
        
        # Create age feature instead of year
        self.df['vehicle_age'] = 2023 - self.df['year']
        
        # Remove extreme outliers
        Q1 = self.df['price'].quantile(0.25)
        Q3 = self.df['price'].quantile(0.75)
        IQR = Q3 - Q1
        self.df = self.df[~((self.df['price'] < (Q1 - 1.5 * IQR)) | 
                           (self.df['price'] > (Q3 + 1.5 * IQR)))]
        
        return self.df
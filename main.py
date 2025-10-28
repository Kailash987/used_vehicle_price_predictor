"""
Main Application File - Used Vehicle Price Prediction
Combines all modules into a single executable script
"""

import pandas as pd
from vehicle_scraper import VehicleDataScraper
from data_preprocessor import DataPreprocessor
from data_analyzer import VehicleDataAnalyzer
from model_trainer import PricePredictor
from price_predictor import VehiclePricePredictor

def main():
    print("=== Used Vehicle Price Prediction System ===")
    
    # Step 1: Data Collection
    print("\n1. Collecting vehicle data...")
    scraper = VehicleDataScraper()
    vehicle_data = scraper.generate_sample_data(200)
    df = pd.DataFrame(vehicle_data)
    print(f"Generated {len(df)} vehicle records")
    
    # Step 2: Data Preprocessing
    print("\n2. Preprocessing data...")
    preprocessor = DataPreprocessor(df)
    df_processed = preprocessor.preprocess()
    
    # Step 3: Exploratory Data Analysis
    print("\n3. Performing data analysis...")
    analyzer = VehicleDataAnalyzer(df, df_processed)
    analyzer.show_summary_statistics()
    analyzer.create_visualizations()
    
    # Step 4: Model Training
    print("\n4. Training prediction models...")
    predictor = PricePredictor(df_processed)
    X_test, y_test, results = predictor.train_models()
    best_model_name = predictor.best_model[0]
    print(f"Best model: {best_model_name}")
    
    # Step 5: Create Prediction Interface
    print("\n5. Setting up prediction interface...")
    best_model = results[best_model_name]['model']
    price_predictor = VehiclePricePredictor(best_model, preprocessor)
    
    # Example prediction
    sample_vehicle = {
        'make': 'Toyota',
        'model': 'Camry',
        'year': 2018,
        'mileage': 45000,
        'condition': 'Good',
        'fuel_type': 'Gasoline',
        'transmission': 'Automatic',
        'engine_size': 2.5,
        'location': 'City 1'
    }
    
    predicted_price = price_predictor.predict_price(sample_vehicle)
    print(f"\nExample Prediction:")
    print(f"2018 Toyota Camry, 45,000 miles, Good condition")
    print(f"Predicted Price: ${predicted_price:,.2f}")
    
    # Save models for later use
    import joblib
    import os
    os.makedirs('saved_models', exist_ok=True)
    
    joblib.dump(best_model, 'saved_models/random_forest_model.pkl')
    joblib.dump(preprocessor, 'saved_models/preprocessor.pkl')
    print("\nModels saved to 'saved_models' directory")
    
    print("\n=== System Ready ===")
    return price_predictor

if __name__ == "__main__":
    predictor = main()
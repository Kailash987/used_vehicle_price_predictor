"""
Data Analysis Module - Exploratory Data Analysis and Visualizations
"""

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

class VehicleDataAnalyzer:
    def __init__(self, df_original, df_processed):
        self.df_original = df_original
        self.df_processed = df_processed
        
    def create_visualizations(self):
        """Create comprehensive visualizations"""
        fig, axes = plt.subplots(2, 3, figsize=(18, 12))
        fig.suptitle('Used Vehicle Data Analysis', fontsize=16, fontweight='bold')
        
        # Price distribution
        axes[0, 0].hist(self.df_original['price'], bins=20, alpha=0.7, color='skyblue', edgecolor='black')
        axes[0, 0].set_title('Price Distribution')
        axes[0, 0].set_xlabel('Price ($)')
        axes[0, 0].set_ylabel('Frequency')
        
        # Price vs Mileage
        axes[0, 1].scatter(self.df_original['mileage'], self.df_original['price'], alpha=0.6)
        axes[0, 1].set_title('Price vs Mileage')
        axes[0, 1].set_xlabel('Mileage')
        axes[0, 1].set_ylabel('Price ($)')
        
        # Price vs Year
        axes[0, 2].scatter(self.df_original['year'], self.df_original['price'], alpha=0.6)
        axes[0, 2].set_title('Price vs Year')
        axes[0, 2].set_xlabel('Year')
        axes[0, 2].set_ylabel('Price ($)')
        
        # Average price by make
        make_price = self.df_original.groupby('make')['price'].mean().sort_values(ascending=False)
        axes[1, 0].barh(range(len(make_price)), make_price.values)
        axes[1, 0].set_yticks(range(len(make_price)))
        axes[1, 0].set_yticklabels(make_price.index)
        axes[1, 0].set_title('Average Price by Make')
        axes[1, 0].set_xlabel('Average Price ($)')
        
        # Correlation heatmap
        numeric_cols = self.df_processed.select_dtypes(include=[np.number]).columns
        correlation_matrix = self.df_processed[numeric_cols].corr()
        im = axes[1, 1].imshow(correlation_matrix, cmap='coolwarm', aspect='auto')
        axes[1, 1].set_xticks(range(len(numeric_cols)))
        axes[1, 1].set_yticks(range(len(numeric_cols)))
        axes[1, 1].set_xticklabels(numeric_cols, rotation=45)
        axes[1, 1].set_yticklabels(numeric_cols)
        axes[1, 1].set_title('Feature Correlation Heatmap')
        plt.colorbar(im, ax=axes[1, 1])
        
        # Condition vs Price
        condition_price = self.df_original.groupby('condition')['price'].mean()
        axes[1, 2].bar(condition_price.index, condition_price.values, color=['green', 'orange', 'red'])
        axes[1, 2].set_title('Average Price by Condition')
        axes[1, 2].set_xlabel('Condition')
        axes[1, 2].set_ylabel('Average Price ($)')
        
        plt.tight_layout()
        plt.show()
        
    def show_summary_statistics(self):
        """Display summary statistics"""
        print("=== SUMMARY STATISTICS ===")
        print(f"Total vehicles: {len(self.df_original)}")
        print(f"Average price: ${self.df_original['price'].mean():.2f}")
        print(f"Price range: ${self.df_original['price'].min():.2f} - ${self.df_original['price'].max():.2f}")
        print(f"Average mileage: {self.df_original['mileage'].mean():.0f} miles")
        print(f"Year range: {self.df_original['year'].min()} - {self.df_original['year'].max()}")
        
        print("\nTop 5 makes by count:")
        print(self.df_original['make'].value_counts().head())
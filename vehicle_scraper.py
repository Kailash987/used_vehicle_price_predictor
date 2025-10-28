"""
Data Collection Module - Web Scraping and Sample Data Generation
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd
import numpy as np

class VehicleDataScraper:
    def __init__(self):
        self.base_urls = {
            'cars_com': 'https://www.cars.com/shopping/results/',
            'auto_trader': 'https://www.autotrader.com/cars-for-sale/all-cars'
        }
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
    
    def scrape_cars_com(self, make='toyota', model='camry', zip_code='90001', max_pages=3):
        """Scrape vehicle data from Cars.com"""
        vehicles_data = []
        
        for page in range(1, max_pages + 1):
            try:
                url = f"{self.base_urls['cars_com']}?dealer_id=&keyword=&list_price_max=&list_price_min=&makes[]={make}&maximum_distance=100&models[]={make}-{model}&page={page}&stock_type=used&year_max=&year_min=&zip={zip_code}"
                
                response = requests.get(url, headers=self.headers)
                soup = BeautifulSoup(response.content, 'html.parser')
                
                # Find vehicle listings
                listings = soup.find_all('div', class_='vehicle-card')[:10]
                
                for listing in listings:
                    try:
                        vehicle = {}
                        
                        # Extract basic info
                        title_elem = listing.find('h2', class_='title')
                        if title_elem:
                            title = title_elem.text.strip()
                            vehicle['title'] = title
                            
                            year_match = title.split(' ')[0]
                            if year_match.isdigit():
                                vehicle['year'] = int(year_match)
                        
                        # Price
                        price_elem = listing.find('span', class_='primary-price')
                        if price_elem:
                            price_text = price_elem.text.strip().replace('$', '').replace(',', '')
                            if price_text.isdigit():
                                vehicle['price'] = int(price_text)
                        
                        # Mileage
                        mileage_elem = listing.find('div', class_='mileage')
                        if mileage_elem:
                            mileage_text = mileage_elem.text.strip().replace(' miles', '').replace(',', '')
                            if mileage_text.replace(' ', '').isdigit():
                                vehicle['mileage'] = int(mileage_text.replace(' ', ''))
                        
                        if all(key in vehicle for key in ['year', 'price', 'mileage']):
                            vehicles_data.append(vehicle)
                            
                    except Exception as e:
                        continue
                        
            except Exception as e:
                break
                
        return vehicles_data
    
    def generate_sample_data(self, n_samples=200):
        """Generate synthetic vehicle data for demonstration"""
        np.random.seed(42)
        
        data = []
        makes_models = [
            ('Toyota', 'Camry'), ('Honda', 'Civic'), ('Ford', 'F-150'),
            ('Chevrolet', 'Silverado'), ('Nissan', 'Altima'), ('BMW', '3 Series'),
            ('Mercedes-Benz', 'C-Class'), ('Audi', 'A4'), ('Hyundai', 'Elantra'),
            ('Kia', 'Optima')
        ]
        
        conditions = ['Excellent', 'Good', 'Fair']
        fuel_types = ['Gasoline', 'Diesel', 'Hybrid', 'Electric']
        transmissions = ['Automatic', 'Manual']
        
        for i in range(n_samples):
            make, model = makes_models[np.random.randint(0, len(makes_models))]
            year = np.random.randint(2010, 2023)
            
            # Price based on year, with some randomness
            base_price = 25000 - (2023 - year) * 1500
            price_variation = np.random.normal(0, 3000)
            price = max(5000, base_price + price_variation)
            
            # Mileage based on age
            avg_miles_per_year = 12000
            base_mileage = (2023 - year) * avg_miles_per_year
            mileage_variation = np.random.normal(0, 20000)
            mileage = max(1000, base_mileage + mileage_variation)
            
            vehicle = {
                'make': make,
                'model': model,
                'year': year,
                'price': int(price),
                'mileage': int(mileage),
                'condition': np.random.choice(conditions),
                'fuel_type': np.random.choice(fuel_types),
                'transmission': np.random.choice(transmissions),
                'engine_size': round(np.random.uniform(1.5, 5.0), 1),
                'location': f"City {np.random.randint(1, 10)}"
            }
            data.append(vehicle)
            
        return data
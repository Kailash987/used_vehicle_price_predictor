// Frontend JavaScript for Vehicle Price Predictor

document.getElementById('vehicleForm').addEventListener('submit', async function(e) {
    e.preventDefault();
    
    // Get form data
    const formData = new FormData(this);
    const vehicleData = {
        make: formData.get('make'),
        model: formData.get('model'),
        year: parseInt(formData.get('year')),
        mileage: parseInt(formData.get('mileage')),
        condition: formData.get('condition'),
        fuel_type: formData.get('fuel_type'),
        transmission: formData.get('transmission'),
        engine_size: parseFloat(formData.get('engine_size')),
        location: 'City 1' // Default location
    };
    
    // Show loading state
    const predictBtn = document.querySelector('.predict-btn');
    predictBtn.textContent = 'Predicting...';
    predictBtn.disabled = true;
    
    try {
        // Send prediction request to backend
        const response = await fetch('/predict', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(vehicleData)
        });
        
        if (!response.ok) {
            throw new Error('Prediction failed');
        }
        
        const result = await response.json();
        
        // Display results
        displayResults(vehicleData, result.predicted_price);
        
    } catch (error) {
        console.error('Error:', error);
        // Fallback: Use mock prediction if backend is not available
        const mockPrice = calculateMockPrice(vehicleData);
        displayResults(vehicleData, mockPrice);
    } finally {
        predictBtn.textContent = 'Predict Price';
        predictBtn.disabled = false;
    }
});

function calculateMockPrice(vehicleData) {
    // Mock pricing algorithm (replace with actual backend call)
    const basePrice = 25000;
    const ageFactor = (2023 - vehicleData.year) * 1500;
    const mileageFactor = vehicleData.mileage * 0.1;
    const conditionMultipliers = { 'Excellent': 1.1, 'Good': 1.0, 'Fair': 0.9 };
    
    let price = basePrice - ageFactor - mileageFactor;
    price *= conditionMultipliers[vehicleData.condition] || 1.0;
    
    // Add some randomness
    price *= (0.9 + Math.random() * 0.2);
    
    return Math.max(1000, Math.round(price));
}

function displayResults(vehicleData, predictedPrice) {
    // Update result title and details
    document.getElementById('resultTitle').textContent = 
        `${vehicleData.year} ${vehicleData.make} ${vehicleData.model}`;
    
    document.getElementById('resultDetails').textContent = 
        `${vehicleData.mileage.toLocaleString()} miles • ${vehicleData.condition} condition • ${vehicleData.transmission}`;
    
    // Animate price counting
    animatePriceCount(predictedPrice);
    
    // Show results section
    document.getElementById('resultsSection').style.display = 'block';
    
    // Scroll to results
    document.getElementById('resultsSection').scrollIntoView({ 
        behavior: 'smooth' 
    });
}

function animatePriceCount(targetPrice) {
    const priceElement = document.getElementById('predictedPrice');
    const duration = 2000; // 2 seconds
    const steps = 60;
    const stepTime = duration / steps;
    const priceStep = targetPrice / steps;
    
    let currentPrice = 0;
    
    const timer = setInterval(() => {
        currentPrice += priceStep;
        if (currentPrice >= targetPrice) {
            currentPrice = targetPrice;
            clearInterval(timer);
        }
        priceElement.textContent = Math.round(currentPrice).toLocaleString();
    }, stepTime);
}

function resetForm() {
    document.getElementById('vehicleForm').reset();
    document.getElementById('resultsSection').style.display = 'none';
}

// Add some interactive features
document.querySelectorAll('input, select').forEach(element => {
    element.addEventListener('focus', function() {
        this.parentElement.classList.add('focused');
    });
    
    element.addEventListener('blur', function() {
        this.parentElement.classList.remove('focused');
    });
});

// Initialize with some default values for demo
document.addEventListener('DOMContentLoaded', function() {
    // Set current year as default
    document.getElementById('year').value = new Date().getFullYear() - 2;
    
    // Add animation to features
    const features = document.querySelectorAll('.feature');
    features.forEach((feature, index) => {
        feature.style.animationDelay = `${index * 0.1}s`;
        feature.classList.add('animate-feature');
    });
});
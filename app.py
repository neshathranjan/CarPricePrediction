from flask import Flask, request, jsonify, render_template
import joblib
import pandas as pd
import numpy as np
import os

app = Flask(__name__)

# Load the model and categories
model = joblib.load('car_price_model.pkl')
categories = joblib.load('categories.pkl')

@app.route('/')
def home():
    # Pass categories to index.html to populate dropdowns
    return render_template('index.html', categories=categories)

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.json
        
        # Prepare data for prediction using the same DataFrame structure as training
        input_data = pd.DataFrame([[
            data['name'],
            data['company'],
            int(data['year']),
            int(data['kms_driven']),
            data['fuel_type']
        ]], columns=['name', 'company', 'year', 'kms_driven', 'fuel_type'])
        
        # Make prediction using the pipeline
        prediction = model.predict(input_data)
        
        # Handle negative predictions (possible with Linear Regression)
        output = max(0, round(prediction[0], 2))
        
        # Format the numbers (convert to Indian system if needed, but for now simple lac/thousand)
        if output >= 100000:
            formatted_price = f"₹ {output/100000:.2f} Lakhs"
        else:
            formatted_price = f"₹ {output:,.0f}"
            
        return jsonify({'prediction': formatted_price})
    
    except Exception as e:
        print(f"Error during prediction: {str(e)}")
        return jsonify({'error': "Prediction failed. Please check inputs."}), 400

if __name__ == "__main__":
    app.run(debug=True)

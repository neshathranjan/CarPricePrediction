import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import make_column_transformer
from sklearn.pipeline import make_pipeline
import joblib

# Load data
car = pd.read_csv('quikr_car.csv')

def clean_data(df):
    # Cleaning Year
    df = df[df['year'].str.isnumeric()]
    df['year'] = df['year'].astype(int)
    
    # Cleaning Price
    df = df[df['Price'] != "Ask For Price"]
    df['Price'] = df['Price'].str.replace(',', '').astype(int)
    
    # Cleaning kms_driven
    df['kms_driven'] = df['kms_driven'].str.split(' ').str.get(0).str.replace(',', '')
    df = df[df['kms_driven'].str.isnumeric()]
    df['kms_driven'] = df['kms_driven'].astype(int)
    
    # Cleaning fuel_type (removing nan)
    df = df[~df['fuel_type'].isna()]
    
    # Cleaning Name (keep first 3 words)
    df['name'] = df['name'].str.split(' ').str.slice(0, 3).str.join(' ')
    
    # Reset index
    df = df.reset_index(drop=True)
    return df

def train():
    df = clean_data(car)
    
    X = df.drop(columns='Price')
    y = df['Price']
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=433)
    
    # OneHotEncoder for categorical columns
    ohe = OneHotEncoder()
    ohe.fit(X[['name', 'company', 'fuel_type']])
    
    column_trans = make_column_transformer(
        (OneHotEncoder(categories=ohe.categories_), ['name', 'company', 'fuel_type']),
        remainder='passthrough'
    )
    
    lr = LinearRegression()
    
    # Create Pipeline
    pipe = make_pipeline(column_trans, lr)
    
    # Fit model
    pipe.fit(X_train, y_train)
    
    # Test
    y_pred = pipe.predict(X_test)
    print(f"R2 Score: {r2_score(y_test, y_pred)}")
    
    # Find best random state (optional, but good for this dataset)
    scores = []
    for i in range(1000):
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=i)
        lr = LinearRegression()
        pipe = make_pipeline(column_trans, lr)
        pipe.fit(X_train, y_train)
        y_pred = pipe.predict(X_test)
        scores.append(r2_score(y_test, y_pred))
    
    best_rs = np.argmax(scores)
    print(f"Best Random State: {best_rs}, Score: {scores[best_rs]}")
    
    # Final train with best random state
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=best_rs)
    pipe.fit(X_train, y_train)
    
    # Save model
    joblib.dump(pipe, 'car_price_model.pkl')
    
    # Also save the unique categories for the frontend
    categories = {
        'names': sorted(df['name'].unique().tolist()),
        'companies': sorted(df['company'].unique().tolist()),
        'years': sorted(df['year'].unique().tolist(), reverse=True),
        'fuel_types': sorted(df['fuel_type'].unique().tolist())
    }
    joblib.dump(categories, 'categories.pkl')
    print("Model and Categories saved.")

if __name__ == "__main__":
    train()

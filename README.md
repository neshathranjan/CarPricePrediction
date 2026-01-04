# CarInsight AI | Premium Car Price Predictor

CarInsight AI is a cutting-edge web application designed to provide accurate car price valuations. Built with a focus on both high-performance machine learning and premium user experience, it allows users to estimate the resale value of vehicles based on real-world market data.

![Hero Banner](screenshots/hero_bg.png)

## ✨ Features

- **Premium Showroom UI**: A dark-themed, ultra-modern interface with glassmorphism and smooth animations.
- **Accurate Predictions**: Powered by a Scikit-learn Linear Regression pipeline trained on a real-world dataset of thousands of car sales.
- **Dynamic Filtering**: The model list dynamically updates based on the selected manufacturer for a seamless user experience.
- **Responsive Design**: Polished and functional across all devices, from desktops to mobile phones.
- **High Readability**: Specifically optimized dropdown menus for maximum clarity in dark mode.

## 🛠️ Tech Stack

- **Backend**: Python, Flask
- **Frontend**: HTML5, CSS3 (Custom Design System), JavaScript (ES6+)
- **Machine Learning**: Scikit-learn, Pandas, NumPy
- **Dataset**: Cleaned Quikr Car Dataset (Real Market Records)

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- pip (Python package manager)

### Installation

1. **Clone the repository**:
   ```bash
   git clone <your-repo-url>
   cd week-2-car-price-predictor
   ```

2. **Install dependencies**:
   ```bash
   pip install flask pandas scikit-learn numpy
   ```

3. **Train the model (Optional)**:
   The pre-trained model `LinearRegressionModel.pkl` is included. To retrain:
   ```bash
   python train_model.py
   ```

### Running the App

1. **Start the Flask server**:
   ```bash
   python app.py
   ```
2. **Open in Browser**:
   Visit `http://127.0.0.1:5000`

## 📊 Model Performance

The current model utilizes a `Pipeline` with `OneHotEncoder` for categorical features (`company`, `name`, `fuel_type`) and achieves an **R2 Score of ~0.79**, providing a reliable baseline for used car valuations in the Indian market.

## 📸 Preview

![App Screenshot](screenshots/prediction_preview.png)

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).

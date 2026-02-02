# 🌬️ Wind Energy Intelligence System

An end-to-end Machine Learning web application that predicts **actual wind turbine energy output** using weather-based parameters.  
This project demonstrates data preprocessing, model training, evaluation, and deployment through a Flask-based interactive dashboard.

---

## 📌 Project Motivation

Wind energy production is highly dependent on environmental conditions.  
Accurate energy prediction helps in:

- Power generation forecasting  
- Grid load balancing  
- Maintenance scheduling  
- Efficient renewable energy management  

This project bridges **machine learning and renewable energy analytics** in a practical and deployable manner.

---

## 📸 Project Preview

### 🌐 Web Application Dashboard
The Flask-based dashboard allows users to input wind parameters and instantly view predicted energy output.

![Wind Energy Dashboard](assets/ui_dashboard.png)

---

## ⚙️ System Workflow

1. Historical wind turbine data is collected  
2. Data preprocessing and feature selection are performed  
3. A Random Forest Regressor is trained  
4. The trained model is saved and integrated into a Flask web application  
5. Predictions are displayed through a professional dashboard UI  

---

## 🧠 Machine Learning Model

- **Algorithm**: Random Forest Regressor  
- **Target Variable**: Actual Power Output (kW)  
- **Input Features**:
  - Wind Speed (m/s)
  - Theoretical Power Curve (kWh)

- **Model Performance**:
  - R² Score ≈ **0.86**

---

## 📊 Exploratory Data Analysis

A correlation heatmap was generated to understand relationships between variables.  
It shows that **wind speed and theoretical power strongly influence actual power output**, while wind direction has minimal impact.

![Correlation Heatmap](assets/correlation_heatmap.png)

---

## 📈 Model Performance Evaluation

The model was evaluated using unseen test data to ensure generalization.

- Evaluation Metric: R² Score
- Result: ~0.86 (Strong predictive capability)

### Actual vs Predicted Power Output

![Model Performance Plot](assets/model_performance.png)

---

## 🧪 Dataset Description

| Column Name | Description |
|------------|-------------|
| Date/Time | Timestamp of measurement |
| LV ActivePower (kW) | Actual power generated |
| Wind Speed (m/s) | Wind speed at turbine |
| Theoretical_Power_Curve (kWh) | Expected power output |
| Wind Direction (°) | Wind direction |

> Note: The original dataset remains unchanged.  
> All preprocessing is handled programmatically for reproducibility.

---

## 📂 Project Structure

Wind_Turbine_Energy_Prediction/
│
├── assets/
│ ├── ui_dashboard.png
│ ├── correlation_heatmap.png
│ └── model_performance.png
│
├── dataset/
│ └── wind_data.csv
│
├── model/
│ └── train_model.ipynb
│
├── Flask/
│ ├── templates/
│ │ └── index.html
│ ├── static/
│ ├── model.sav
│ └── windApp.py
│
├── README.md
├── CONTRIBUTING.md
└── .gitignore



---

## ▶️ How to Run the Project

### 1️⃣ Clone the repository
```bash
git clone https://github.com/pavan-nune/Wind-Turbine-Energy-Prediction.git
cd Wind-Turbine-Energy-Prediction/Flask

2️⃣ Install dependencies
pip install numpy pandas matplotlib seaborn scikit-learn flask

3️⃣ Run the Flask application
python windApp.py


Open your browser and navigate to:

http://127.0.0.1:5000/

```

🚀 Future Enhancements

Real-time weather API integration

Interactive graphs and analytics

Prediction confidence intervals

Cloud deployment




---


```bash
git add README.md assets/
git commit -m "Update README with images and detailed documentation"
git push origin main



from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# Load the trained model
model = pickle.load(open('model.sav', 'rb'))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    wind_speed = float(request.form['wind_speed'])
    theoretical_power = float(request.form['theoretical_power'])

    prediction = model.predict([[wind_speed, theoretical_power]])
    output = round(prediction[0], 2)

    return render_template(
        'index.html',
        prediction_text=f'Predicted Energy Output: {output} kW'
    )

if __name__ == "__main__":
    app.run(debug=True)

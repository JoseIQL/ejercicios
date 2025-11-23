# app.py
from flask import Flask, request, jsonify, render_template
import pickle

with open('review_model.pkl', 'rb') as file:
    model = pickle.load(file)

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        review = request.form['review']
        
        prediction = model.predict([review])
        
        if prediction == 1:
            result = "Positiva"
        else:
            result = "Negativa"
        
        return render_template('index.html', result=result)
    
    except Exception as e:
        return render_template('index.html', error=str(e))

if __name__ == '__main__':
    app.run(debug=True)

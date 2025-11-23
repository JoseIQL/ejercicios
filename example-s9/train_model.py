# train_model.py
import pickle
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.datasets import fetch_20newsgroups
import pandas as pd

# Dataset simulado con reseñas (usamos 20 Newsgroups como ejemplo)
# Esto se puede reemplazar con un dataset real de reseñas si se tiene.
data = {
    'text': [
        "Me encantó este producto, lo recomiendo",
        "Horrible, no lo compraría nunca",         
        "Muy buen producto, excelente calidad",    
        "Terrible, no funciona como esperaba",     
        "Increíble, superó mis expectativas",      
        "No lo recomiendo, es un desastre",        
        "El mejor producto que he comprado",      
        "No vale la pena, muy malo", 
                   
    ],
    'label': [1, 0, 1, 0, 1, 0, 1, 0]  # 1: positiva, 0: negativa
}

df = pd.DataFrame(data)

X_train, X_test, y_train, y_test = train_test_split(df['text'], df['label'], test_size=0.25, random_state=42)

model = make_pipeline(TfidfVectorizer(), LogisticRegression())

model.fit(X_train, y_train)

with open('review_model.pkl', 'wb') as file:
    pickle.dump(model, file)

print("Modelo entrenado y guardado con éxito.")

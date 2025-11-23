from flask import Flask, render_template, request, jsonify
from transformers import pipeline
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if not OPENAI_API_KEY:
    raise ValueError("La variable de entorno OPENAI_API_KEY no está configurada correctamente.")

qa_pipeline = pipeline(
    "question-answering",
    model="distilbert-base-uncased-distilled-squad",
    tokenizer="distilbert-base-uncased-distilled-squad",
    use_auth_token=OPENAI_API_KEY
)

contexto = """
Podés reservar turnos médicos por Internet, llamando al hospital, o de modo presencial.
El horario de atención es de lunes a viernes de 8:00 a 17:00.
Se requiere DNI y datos de contacto.
"""

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    pregunta = data.get('prompt', '').strip()

    if not pregunta:
        return jsonify({'response': 'Por favor, escribí una pregunta.'})

    try:
        resultado = qa_pipeline({
            'question': pregunta,
            'context': contexto
        })
        respuesta = resultado.get('answer', 'No encontré una respuesta adecuada.')
    except Exception:
        respuesta = "Hubo un error al procesar tu pregunta. Por favor intenta de nuevo."

    return jsonify({'response': respuesta})

@app.route('/faqs', methods=['GET'])
def faqs():
    preguntas_frecuentes = [
        "¿Cómo reservo un turno?",
        "¿Cuál es el horario de atención?",
        "¿Qué especialidades tienen disponibles?",
        "¿Cómo cancelo un turno?"
    ]
    return jsonify(preguntas_frecuentes)

if __name__ == '__main__':
    app.run(debug=True)

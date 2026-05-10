import os
import joblib
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

# 1. Configuración de rutas
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "..", "diabetes_model.pkl")

# 2. Cargar el modelo
# Asegúrate de que el archivo .pkl esté en la carpeta principal
model = joblib.load(MODEL_PATH)

# 3. Inicializar App
app = FastAPI(
    title="Diabetes Prediction API",
    description="Sistema inteligente de predicción de riesgo de diabetes usando Machine Learning",
    version="1.0.0"
    )

# 4. CONFIGURACIÓN DE CORS
# Permite que el frontend (puerto 5173/5174) se comunique con este backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 5. Definición de los datos de entrada
class PatientData(BaseModel):
    Pregnancies: int
    Glucose: float
    BloodPressure: float
    SkinThickness: float
    Insulin: float
    BMI: float
    DiabetesPedigreeFunction: float
    Age: int

@app.get("/")
def home():
    return {"message": "API de Predicción de Diabetes activa"}

@app.post("/predict")
def predict(data: PatientData):
    # Convertimos los datos recibidos a un formato que el modelo entienda
    input_data = pd.DataFrame([data.model_dump()])
    
    # Realizamos la predicción (0 o 1)
    prediction = model.predict(input_data)[0]
    
    # Intentamos obtener la probabilidad real si el modelo lo permite
    try:
        # predict_proba devuelve una lista de listas [[prob_sano, prob_diabetico]]
        probabilities = model.predict_proba(input_data)[0]
        probability = float(probabilities[1]) # Probabilidad de ser diabético
    except:
        # Si el modelo no soporta probabilidades, enviamos un valor base
        probability = 0.85 if int(prediction) == 1 else 0.15
    
    # Retornamos los datos tal cual los espera tu nuevo App.jsx
    return {
        "prediction": int(prediction),
        "probability": probability
    }

import { useState } from 'react'
import axios from 'axios'
import './App.css' // Importante para que cargue los estilos del PASO 8

function App() {
  const [formData, setFormData] = useState({
    Pregnancies: 0,
    Glucose: 120,
    BloodPressure: 70,
    SkinThickness: 20,
    Insulin: 79,
    BMI: 32.0,
    DiabetesPedigreeFunction: 0.5,
    Age: 33
  })

  // Ahora result será un objeto { prediction: 0/1, probability: 0.85 }
  const [result, setResult] = useState(null)

  const handleChange = (e) => {
    setFormData({ ...formData, [e.target.name]: e.target.value })
  }

  const handlePredict = async (e) => {
    // Si usas un form, esto evita que la página se recargue
    if (e) e.preventDefault(); 
    
    try {
      const response = await axios.post('http://127.0.0.1:8000/predict', formData)
      
      // Guardamos todo el objeto de respuesta (trae prediction y probability)
      setResult(response.data)
    } catch (error) {
      console.error(error)
      alert('Error al conectar con el servidor')
    }
  }

  return (
    <div className="container">
      <div className="card">
        <h1>🩺 Predictor de Diabetes</h1>
        
        <form onSubmit={handlePredict}>
          {Object.keys(formData).map((key) => (
            <div key={key} style={{ marginBottom: '10px' }}>
              <label style={{ display: 'block', fontWeight: 'bold', fontSize: '12px' }}>{key}</label>
              <input 
                type="number" 
                name={key} 
                value={formData[key]} 
                onChange={handleChange} 
                placeholder={key}
              />
            </div>
          ))}

          <button type="submit">
            Realizar Predicción
          </button>
        </form>

        {result && (
          <div className="result">
            <h2 style={{ color: result.prediction === 1 ? "#dc3545" : "#28a745" }}>
              {result.prediction === 1 
                ? "⚠️ Alto riesgo de diabetes" 
                : "✅ Bajo riesgo de diabetes"}
            </h2>
            
            <p style={{ fontWeight: 'bold', marginTop: '10px' }}>
              Probabilidad: {(result.probability * 100).toFixed(2)}%
            </p>
          </div>
        )}
      </div>
    </div>
  )
}

export default App

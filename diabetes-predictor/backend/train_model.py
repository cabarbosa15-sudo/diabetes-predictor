import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Cargar dataset
df = pd.read_csv("backend/diabetes.csv")

# Mostrar primeras filas
print(df.head())

# Información general
print(df.info())

# Estadísticas
print(df.describe())

# Valores nulos
print(df.isnull().sum())

# Distribución de clases
sns.countplot(x='Outcome', data=df)
plt.title("Distribución Diabetes")
plt.show()

# Correlación
plt.figure(figsize=(10,8))
sns.heatmap(df.corr(), annot=True, cmap='coolwarm')
plt.title("Mapa de correlación")
plt.show()
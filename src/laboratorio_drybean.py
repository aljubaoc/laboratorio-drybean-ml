"""
Laboratorio Machine Learning - Dry Bean Dataset
CRISP-DM + TDSP + Scrum ML

Autor: [Tu nombre]
Fecha: 09/05/2026
Dataset: Dry Bean Dataset (UCI ML Repository)
"""

# =============================================================================
# 1. IMPORTACIÓN DE LIBRERÍAS
# =============================================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from ucimlrepo import fetch_ucirepo
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, f1_score, classification_report, ConfusionMatrixDisplay
import joblib

print("=" * 80)
print("LABORATORIO DRY BEAN - CLASIFICACIÓN DE VARIEDADES DE FRIJOL")
print("=" * 80)

# =============================================================================
# 2. CARGA DE DATOS - CRISP-DM: Comprensión de datos
# =============================================================================

print("\n[PASO 1] Descargando dataset desde UCI...")
dry_bean = fetch_ucirepo(id=602)

# Separar variables predictoras y objetivo
X = dry_bean.data.features
y = dry_bean.data.targets

# Crear dataframe combinado
df = pd.concat([X, y], axis=1)

print(f"✓ Dataset cargado exitosamente")
print(f"  - Dimensiones: {df.shape[0]} filas × {df.shape[1]} columnas")
print(f"\nPrimeras 5 filas:")
print(df.head())

# =============================================================================
# 3. ANÁLISIS EXPLORATORIO - CRISP-DM: Comprensión de datos
# =============================================================================

print("\n" + "=" * 80)
print("[PASO 2] Análisis exploratorio de datos")
print("=" * 80)

# Información general del dataset
print("\n--- Información del dataset ---")
print(df.info())

# Estadísticas descriptivas
print("\n--- Estadísticas descriptivas ---")
print(df.describe())

# Verificar valores nulos
print("\n--- Valores nulos por columna ---")
missing_values = df.isna().sum()
print(missing_values[missing_values > 0] if missing_values.sum() > 0 else "✓ No hay valores nulos")

# Verificar duplicados
duplicated_rows = df.duplicated().sum()
print(f"\n--- Filas duplicadas ---")
print(f"Total: {duplicated_rows}")

# Eliminar duplicados si existen
if duplicated_rows > 0:
    df = df.drop_duplicates()
    print(f"✓ Duplicados eliminados. Nuevas dimensiones: {df.shape}")

# Distribución de clases
print("\n--- Distribución de la variable objetivo 'Class' ---")
class_counts = df["Class"].value_counts()
print(class_counts)

# Gráfico de distribución de clases
print("\n--- Generando gráfico de distribución de clases ---")
plt.figure(figsize=(10, 6))
class_counts.plot(kind="bar", color='steelblue')
plt.title("Distribución de clases de frijol", fontsize=14, fontweight='bold')
plt.xlabel("Clase de frijol", fontsize=12)
plt.ylabel("Cantidad de registros", fontsize=12)
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig("outputs/reports/distribucion_clases.png", dpi=300, bbox_inches='tight')
print("✓ Gráfico guardado en: outputs/reports/distribucion_clases.png")
plt.close()

# =============================================================================
# 4. PREPARACIÓN DE DATOS - CRISP-DM: Preparación de datos
# =============================================================================

print("\n" + "=" * 80)
print("[PASO 3] Preparación de datos")
print("=" * 80)

# Separar variables predictoras y objetivo
X = df.drop(columns="Class")
y = df["Class"]

print(f"\n--- Separación de variables ---")
print(f"Variables predictoras (X): {X.shape[1]} columnas")
print(f"Variable objetivo (y): {y.name}")

# Separar datos en entrenamiento (80%) y prueba (20%)
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print(f"\n--- División train/test ---")
print(f"Datos de entrenamiento: {X_train.shape[0]} registros ({X_train.shape[0]/len(df)*100:.1f}%)")
print(f"Datos de prueba: {X_test.shape[0]} registros ({X_test.shape[0]/len(df)*100:.1f}%)")
print(f"✓ Separación estratificada aplicada (mantiene proporción de clases)")
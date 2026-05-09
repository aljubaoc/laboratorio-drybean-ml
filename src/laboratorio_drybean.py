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

# Guardar dataset limpio
print("\n--- Guardando dataset limpio ---")
df.to_csv("data/processed/dry_bean_clean.csv", index=False)
print("✓ Dataset limpio guardado en: data/processed/dry_bean_clean.csv")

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

# =============================================================================
# 5. MODELADO - CRISP-DM: Modelado - MODELO BASELINE
# =============================================================================

print("\n" + "=" * 80)
print("[PASO 4] Entrenamiento de modelo BASELINE - Regresión Logística")
print("=" * 80)

# Crear pipeline con escalamiento y regresión logística
baseline_model = Pipeline(steps=[
    ("scaler", StandardScaler()),
    ("classifier", LogisticRegression(max_iter=1000, random_state=42))
])

print("\n--- Entrenando modelo baseline ---")
baseline_model.fit(X_train, y_train)
print("✓ Modelo baseline entrenado exitosamente")

# Predicciones
y_pred_baseline = baseline_model.predict(X_test)

# Evaluación
accuracy_baseline = accuracy_score(y_test, y_pred_baseline)
f1_baseline = f1_score(y_test, y_pred_baseline, average="macro")

print("\n--- RESULTADOS MODELO BASELINE ---")
print(f"Accuracy: {accuracy_baseline:.4f} ({accuracy_baseline*100:.2f}%)")
print(f"F1 Score (macro): {f1_baseline:.4f}")
print("\n--- Reporte de clasificación ---")
print(classification_report(y_test, y_pred_baseline))

# =============================================================================
# 6. MODELADO - MODELO MEJORADO - Random Forest
# =============================================================================

print("\n" + "=" * 80)
print("[PASO 5] Entrenamiento de modelo MEJORADO - Random Forest")
print("=" * 80)

# Crear y entrenar Random Forest
forest_model = RandomForestClassifier(
    n_estimators=200,
    random_state=42,
    class_weight="balanced"
)

print("\n--- Entrenando Random Forest (200 árboles) ---")
forest_model.fit(X_train, y_train)
print("✓ Random Forest entrenado exitosamente")

# Predicciones
y_pred_forest = forest_model.predict(X_test)

# Evaluación
accuracy_forest = accuracy_score(y_test, y_pred_forest)
f1_forest = f1_score(y_test, y_pred_forest, average="macro")

print("\n--- RESULTADOS RANDOM FOREST ---")
print(f"Accuracy: {accuracy_forest:.4f} ({accuracy_forest*100:.2f}%)")
print(f"F1 Score (macro): {f1_forest:.4f}")
print("\n--- Reporte de clasificación ---")
print(classification_report(y_test, y_pred_forest))

# =============================================================================
# 7. EVALUACIÓN - CRISP-DM: Evaluación
# =============================================================================

print("\n" + "=" * 80)
print("[PASO 6] Comparación de modelos")
print("=" * 80)

# Tabla comparativa
results = pd.DataFrame({
    "Modelo": ["Logistic Regression", "Random Forest"],
    "Accuracy": [accuracy_baseline, accuracy_forest],
    "F1 Macro": [f1_baseline, f1_forest]
})

print("\n--- COMPARACIÓN DE MODELOS ---")
print(results.to_string(index=False))

# Guardar comparación en CSV
results.to_csv("outputs/reports/comparacion_modelos.csv", index=False)
print("✓ Comparación guardada en: outputs/reports/comparacion_modelos.csv")

# Gráfico de comparación de modelos
print("--- Generando gráfico de comparación ---")
fig, axes = plt.subplots(1, 2, figsize=(12, 5))

# Gráfico 1: Accuracy
results.plot(x='Modelo', y='Accuracy', kind='bar', ax=axes[0], color=['steelblue', 'coral'], legend=False)
axes[0].set_title('Comparación de Accuracy', fontsize=12, fontweight='bold')
axes[0].set_ylabel('Accuracy', fontsize=11)
axes[0].set_xlabel('Modelo', fontsize=11)
axes[0].set_ylim([0.88, 0.95])
axes[0].axhline(y=0.90, color='green', linestyle='--', alpha=0.5, label='Objetivo 90%')
axes[0].legend()
axes[0].tick_params(axis='x', rotation=45)

# Gráfico 2: F1 Macro
results.plot(x='Modelo', y='F1 Macro', kind='bar', ax=axes[1], color=['steelblue', 'coral'], legend=False)
axes[1].set_title('Comparación de F1 Macro', fontsize=12, fontweight='bold')
axes[1].set_ylabel('F1 Macro', fontsize=11)
axes[1].set_xlabel('Modelo', fontsize=11)
axes[1].set_ylim([0.88, 0.95])
axes[1].tick_params(axis='x', rotation=45)

plt.tight_layout()
plt.savefig("outputs/reports/comparacion_modelos.png", dpi=300, bbox_inches='tight')
print("✓ Gráfico de comparación guardado en: outputs/reports/comparacion_modelos.png")
plt.close()

# Determinar mejor modelo
best_model_idx = results["F1 Macro"].idxmax()
best_model_name = results.loc[best_model_idx, "Modelo"]
print(f"\n✓ Mejor modelo según F1 Macro: {best_model_name}")

# Decisión: usar Random Forest como modelo final
final_model = forest_model
final_predictions = y_pred_forest
print(f"✓ Modelo final seleccionado: Random Forest")

# Matriz de confusión
print("\n--- Generando matriz de confusión ---")
fig, ax = plt.subplots(figsize=(10, 8))
ConfusionMatrixDisplay.from_predictions(
    y_test,
    final_predictions,
    ax=ax,
    cmap='Blues',
    xticks_rotation=45
)
plt.title("Matriz de Confusión - Random Forest", fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig("outputs/reports/matriz_confusion.png", dpi=300, bbox_inches='tight')
print("✓ Matriz de confusión guardada en: outputs/reports/matriz_confusion.png")
plt.close()

# Importancia de variables
print("\n--- Calculando importancia de variables ---")
feature_importance = pd.DataFrame({
    "Variable": X.columns,
    "Importancia": final_model.feature_importances_
})
feature_importance = feature_importance.sort_values(by="Importancia", ascending=False)

print("\n--- Top 10 variables más importantes ---")
print(feature_importance.head(10).to_string(index=False))

# Gráfico de importancia
plt.figure(figsize=(10, 6))
feature_importance.head(10).plot(
    x="Variable",
    y="Importancia",
    kind="barh",
    color='coral',
    legend=False
)
plt.title("Top 10 Variables Más Importantes - Random Forest", fontsize=14, fontweight='bold')
plt.xlabel("Importancia", fontsize=12)
plt.ylabel("Variable", fontsize=12)
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig("outputs/reports/importancia_variables.png", dpi=300, bbox_inches='tight')
print("✓ Gráfico guardado en: outputs/reports/importancia_variables.png")
plt.close()

# =============================================================================
# 8. DESPLIEGUE - CRISP-DM: Despliegue
# =============================================================================

print("\n" + "=" * 80)
print("[PASO 7] Guardando modelo final")
print("=" * 80)

# Guardar modelo
model_path = "outputs/models/random_forest_drybean.joblib"
joblib.dump(final_model, model_path)
print(f"✓ Modelo guardado en: {model_path}")

# Guardar también el scaler del baseline (por si se usa)
scaler_path = "outputs/models/baseline_pipeline.joblib"
joblib.dump(baseline_model, scaler_path)
print(f"✓ Pipeline baseline guardado en: {scaler_path}")

# Probar carga del modelo y predicción
print("\n--- Probando carga y predicción del modelo ---")
loaded_model = joblib.load(model_path)
sample = X_test.iloc[[0]]
prediction = loaded_model.predict(sample)
real_value = y_test.iloc[0]

print(f"Predicción: {prediction[0]}")
print(f"Valor real: {real_value}")
print(f"✓ {'CORRECTA' if prediction[0] == real_value else 'INCORRECTA'}")

# Función reutilizable para predicciones
def predict_bean_class(model, input_data):
    """
    Función para predecir la clase de frijol dado un modelo y datos de entrada.
    
    Args:
        model: Modelo entrenado
        input_data: DataFrame con las características del frijol
    
    Returns:
        str: Clase predicha
    """
    prediction = model.predict(input_data)
    return prediction[0]

print("\n--- Probando función de predicción ---")
example_prediction = predict_bean_class(loaded_model, sample)
print(f"Resultado de función: {example_prediction}")

print("\n" + "=" * 80)
print("LABORATORIO COMPLETADO EXITOSAMENTE")
print("=" * 80)
print("\nArchivos generados:")
print("  - outputs/reports/distribucion_clases.png")
print("  - outputs/reports/matriz_confusion.png")
print("  - outputs/reports/importancia_variables.png")
print("  - outputs/models/random_forest_drybean.joblib")
print("  - outputs/models/baseline_pipeline.joblib")
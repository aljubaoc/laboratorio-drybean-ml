# EVIDENCIA SCRUM ML - Laboratorio Dry Bean

**Proyecto:** Clasificación de Variedades de Frijol Seco  
**Fecha:** 09/05/2026  
**Equipo:** Alvaro Julián Barco Ocampo (roles simulados)

---

## 1. ROLES DEL EQUIPO (Simulados)

| Rol | Responsabilidades Asumidas |
|-----|---------------------------|
| **Product Owner** | Definir objetivos del proyecto: construir modelo de clasificación con accuracy > 90% |
| **Scrum Master** | Organizar tareas, gestionar backlog, coordinar sprints |
| **Data Engineer/Analyst** | Preparación y limpieza de datos, análisis exploratorio |
| **ML Engineer** | Entrenamiento, evaluación y comparación de modelos |

---

## 2. PRODUCT BACKLOG

| ID | Historia de Usuario | Prioridad | Estado | Sprint |
|----|---------------------|-----------|--------|--------|
| PB-01 | Como analista, quiero cargar datos reales para analizarlos | Alta | ✅ Hecho | Sprint 1 |
| PB-02 | Como científico de datos, quiero revisar la calidad de los datos | Alta | ✅ Hecho | Sprint 1 |
| PB-03 | Como equipo, queremos separar datos en train/test de forma estratificada | Alta | ✅ Hecho | Sprint 1 |
| PB-04 | Como equipo, queremos un modelo baseline para comparación | Alta | ✅ Hecho | Sprint 2 |
| PB-05 | Como equipo, queremos mejorar el desempeño con un modelo avanzado | Media | ✅ Hecho | Sprint 2 |
| PB-06 | Como usuario final, quiero entender los resultados con visualizaciones | Alta | ✅ Hecho | Sprint 2 |
| PB-07 | Como equipo técnico, quiero reproducibilidad guardando el modelo | Alta | ✅ Hecho | Sprint 2 |
| PB-08 | Como equipo, queremos documentación profesional del proyecto | Alta | ✅ Hecho | Sprint 3 |

---

## 3. PLANIFICACIÓN DE SPRINTS

### **Sprint 1: Comprensión y Preparación de Datos**
**Duración:** 1 sesión  
**Objetivo:** Cargar, explorar y preparar el dataset

**Tareas completadas:**
- ✅ Configurar estructura TDSP del proyecto
- ✅ Crear entorno virtual e instalar dependencias
- ✅ Descargar dataset desde UCI Repository
- ✅ Análisis exploratorio (dimensiones, tipos, estadísticas)
- ✅ Verificar valores nulos y duplicados
- ✅ Eliminar duplicados (si existen)
- ✅ Visualizar distribución de clases
- ✅ Separar datos en train (80%) y test (20%) con estratificación

**Entregables Sprint 1:**
- Dataset cargado y limpio
- Gráfico de distribución de clases
- Separación train/test lista
- Repositorio Git inicializado

**Definition of Done Sprint 1:**
- [x] Dataset se carga sin errores
- [x] No hay valores nulos
- [x] Duplicados eliminados
- [x] Gráfico de distribución generado
- [x] Train/test separados con stratify

---

### **Sprint 2: Modelado y Evaluación**
**Duración:** 1 sesión  
**Objetivo:** Entrenar, evaluar y comparar modelos

**Tareas completadas:**
- ✅ Entrenar modelo baseline (Logistic Regression con StandardScaler)
- ✅ Evaluar baseline con Accuracy y F1 Macro
- ✅ Entrenar modelo mejorado (Random Forest)
- ✅ Evaluar Random Forest con métricas
- ✅ Comparar ambos modelos
- ✅ Generar matriz de confusión
- ✅ Calcular importancia de variables
- ✅ Guardar modelos con joblib

**Entregables Sprint 2:**
- Modelo baseline entrenado
- Modelo Random Forest entrenado
- Tabla comparativa de métricas
- Matriz de confusión
- Gráfico de importancia de variables
- Modelos guardados (.joblib)

**Definition of Done Sprint 2:**
- [x] Baseline alcanza accuracy > 85%
- [x] Random Forest entrenado exitosamente
- [x] Métricas calculadas (Accuracy, F1, Precision, Recall)
- [x] Matriz de confusión generada
- [x] Modelos guardados y cargables
- [x] Comparación documentada

---

### **Sprint 3: Despliegue y Documentación**
**Duración:** 1 sesión  
**Objetivo:** Preparar entrega final profesional

**Tareas completadas:**
- ✅ Probar carga del modelo guardado
- ✅ Crear función reutilizable de predicción
- ✅ Documentar README profesional
- ✅ Crear evidencia Scrum ML
- ✅ Preparar entrega de archivos
- ✅ Versionado final con Git

**Entregables Sprint 3:**
- README.md profesional
- Documento de evidencia Scrum ML
- Todos los gráficos organizados
- Código documentado
- Repositorio Git completo

**Definition of Done Sprint 3:**
- [x] Modelo se puede cargar y usar
- [x] Función de predicción probada
- [x] README completo y claro
- [x] Evidencia Scrum documentada
- [x] Proyecto reproducible

---

## 4. TABLERO SCRUM (Kanban Simulado)

### Estado Final del Tablero

| Por Hacer | En Progreso | Hecho |
|-----------|-------------|-------|
| - | - | PB-01: Cargar datos |
| - | - | PB-02: Revisar calidad |
| - | - | PB-03: Separar train/test |
| - | - | PB-04: Modelo baseline |
| - | - | PB-05: Random Forest |
| - | - | PB-06: Visualizaciones |
| - | - | PB-07: Guardar modelo |
| - | - | PB-08: Documentación |

**Todas las tareas completadas exitosamente ✅**

---

## 5. DAILY SCRUM SIMULADO

### Daily Scrum - Día 1 (Sprint 1)
| ¿Qué hice? | ¿Qué haré? | ¿Bloqueos? |
|------------|------------|------------|
| Configuré el entorno | Cargar y explorar datos | Ninguno |

### Daily Scrum - Día 2 (Sprint 2)
| ¿Qué hice? | ¿Qué haré? | ¿Bloqueos? |
|------------|------------|------------|
| Preparé datos y train/test | Entrenar modelos | Ninguno |

### Daily Scrum - Día 3 (Sprint 3)
| ¿Qué hice? | ¿Qué haré? | ¿Bloqueos? |
|------------|------------|------------|
| Entrené y evalué modelos | Documentar y entregar | Ninguno |

---

## 6. RETROSPECTIVA DEL PROYECTO

### ¿Qué salió bien? ✅
1. **Estructura TDSP clara:** Organizar carpetas desde el inicio facilitó todo el trabajo
2. **Datos de buena calidad:** Sin valores nulos, solo duplicados fáciles de eliminar
3. **Modelos con buen desempeño:** Ambos modelos superaron 91% de accuracy
4. **Reproducibilidad garantizada:** Git, requirements.txt y random_state aseguran que cualquiera pueda replicar
5. **Visualizaciones claras:** Las gráficas ayudan a entender distribución, confusión e importancia

### ¿Qué fue difícil? ⚠️
1. **Problema inicial con notebooks:** La vista de salidas en Jupyter de VS Code no funcionaba, tuve que cambiar a script .py
2. **Interpretación de métricas:** Al principio costó entender por qué usar F1 macro en lugar de solo accuracy
3. **Decisión entre modelos:** Ambos tuvieron desempeño casi idéntico, difícil justificar cuál elegir

### ¿Qué mejoraríamos en el siguiente sprint? 🚀
1. **Validación cruzada:** Usar cross_val_score para tener métricas más robustas
2. **Búsqueda de hiperparámetros:** Aplicar GridSearchCV para optimizar Random Forest
3. **Análisis de errores:** Revisar en detalle qué clases se confunden más y por qué
4. **Pipeline completo:** Integrar preprocesamiento y modelo en un solo pipeline para Random Forest
5. **Pruebas con datos nuevos:** Conseguir imágenes reales y extraer features para probar el modelo

### ¿Qué aprendizaje técnico obtuvimos? 📚
1. **CRISP-DM en la práctica:** Estructura lógica que guía cada decisión del proyecto
2. **TDSP como estándar:** La organización de carpetas y versionado son fundamentales
3. **Scrum ML adaptado:** Los sprints cortos funcionan bien para proyectos de ML
4. **Importancia del baseline:** Siempre empezar con un modelo simple para comparar
5. **Reproducibilidad es clave:** Sin random_state, requirements.txt y Git, el proyecto no es profesional

---

## 7. DEFINITION OF DONE DEL PROYECTO COMPLETO

- [x] El código corre de inicio a fin sin errores
- [x] El dataset se descarga correctamente desde UCI
- [x] Se reportan valores nulos y duplicados
- [x] Se entrena al menos un modelo baseline (Logistic Regression) ✅
- [x] Se entrena un modelo alternativo (Random Forest) ✅
- [x] Se comparan modelos con Accuracy y F1 Macro ✅
- [x] Se incluye matriz de confusión ✅
- [x] Se guarda el modelo final (.joblib) ✅
- [x] Se explica el resultado en lenguaje comprensible ✅
- [x] Se documenta la relación con CRISP-DM, TDSP y Scrum ML ✅
- [x] Código versionado con Git ✅
- [x] README profesional creado ✅

**✅ PROYECTO COMPLETADO SEGÚN DEFINITION OF DONE**

---

## 8. MÉTRICAS DEL PROYECTO

| Métrica | Valor |
|---------|-------|
| Total de tareas en backlog | 8 |
| Tareas completadas | 8 |
| Sprints planificados | 3 |
| Sprints completados | 3 |
| Commits realizados | 3 |
| Accuracy modelo final | 91.92% |
| F1 Macro modelo final | 0.9302 |

---

## 9. CONCLUSIONES SCRUM ML

1. **Trabajo individual simulando roles es viable** pero más lento que un equipo real
2. **La metodología ágil funcionó bien** para un proyecto de ML de tamaño medio
3. **Los sprints de 1 sesión fueron adecuados** para el alcance del laboratorio
4. **El backlog bien definido** facilitó saber qué hacer en cada momento
5. **La retrospectiva es valiosa** aunque sea individual, ayuda a identificar mejoras

---

**Elaborado por:** Alvaro Julian Barco Ocampo  
**Fecha de entrega:** 09/05/2026  
**Proyecto:** Laboratorio Machine Learning - Dry Bean Dataset

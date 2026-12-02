# Analizador de Sentimientos en la Nube

**Estudiante:** [Tu nombre]
**Asignatura:** Computación en la Nube — Ing. Asalia Zavala

## Descripción
Servicio web de Procesamiento de Lenguaje Natural que clasifica reseñas o comentarios en español como
**Positivo**, **Negativo** o **Neutral**. El modelo es un pipeline de Scikit-Learn
(limpieza de texto → `TfidfVectorizer` de palabras y caracteres → `LogisticRegression`)
entrenado en Google Colab y desplegado en Streamlit Community Cloud.

## Enlaces
- Dataset (Kaggle): [ENLACE AL DATASET]
- Notebook en Google Colab: [ENLACE AL NOTEBOOK]
- Aplicación en Streamlit: [https://tu-proyecto.streamlit.app]

## Datos y etiquetas
*Multilingual Amazon Reviews Corpus*, solo reseñas en español (título + cuerpo).
Etiquetas a partir de las estrellas: **1–2 → Negativo**, **3 → Neutral**, **4–5 → Positivo**.
Dataset de trabajo: 9,998 reseñas (modo B).

## Resultados
| Métrica | Valor |
|---|---|
| Accuracy (prueba 20 %) | 72.0% |
| F1 macro (prueba 20 %) | 0.682 |

## Estructura
```
app.py · preprocesamiento.py · requirements.txt · modelo_sentimientos.joblib · entrenamiento.ipynb · README.md
```

## Ejecución local
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Evidencias
![Métricas en Colab](capturas/metricas_colab.png)
![App en Streamlit](capturas/app_streamlit.png)

import joblib
import numpy as np
import streamlit as st

import preprocesamiento  # noqa: F401  (requerido para deserializar el pipeline)

st.set_page_config(page_title="Analizador de Sentimientos", page_icon="💬", layout="centered")

ESTILO = {
    "positivo": ("Positivo", "#257de0"),
    "negativo": ("Negativo", "#ec4647"),
    "neutral":  ("Neutral",  "#8c8c8c"),
}
UMBRAL_CONFIANZA = 0.50


@st.cache_resource
def cargar_modelo():
    return joblib.load("modelo_sentimientos.joblib")


modelo = cargar_modelo()

st.title("Analizador de Sentimientos")
st.subheader("Creado por [@IsaakLopez](https://github.com/IsaakLopez)")
st.write("Escribe o pega una reseña o comentario en español y el modelo lo clasificará como "
         "**Positivo**, **Negativo** o **Neutral**.")

texto = st.text_area("Reseña o comentario", height=150,
                     placeholder="Ej.: Llegó rápido y funciona perfecto, muy contento con la compra.")

if st.button("Analizar Sentimiento", type="primary"):
    if not texto.strip():
        st.warning("Escribe un texto antes de analizar.")
    else:
        probas = modelo.predict_proba([texto])[0]
        clases = list(modelo.classes_)
        i = int(np.argmax(probas))
        nombre, color = ESTILO[clases[i]]

        st.markdown(
            f"<div style='padding:1rem 1.25rem;border-radius:10px;border-left:6px solid {color};"
            f"background:rgba(127,127,127,0.08)'>"
            f"<div style='font-size:0.9rem;opacity:0.7'>Sentimiento predicho</div>"
            f"<div style='font-size:2rem;font-weight:700;color:{color}'>{nombre}</div>"
            f"<div>Confianza del modelo: <b>{probas[i]:.1%}</b></div></div>",
            unsafe_allow_html=True)

        if probas[i] < UMBRAL_CONFIANZA:
            st.info("Confianza baja: el texto puede ser ambiguo o muy distinto a las reseñas "
                    "con las que se entrenó el modelo.")

        st.subheader("Probabilidad por clase")
        for c in ["positivo", "neutral", "negativo"]:
            p = float(probas[clases.index(c)])
            st.write(f"{ESTILO[c][0]}: {p:.1%}")
            st.progress(p)

st.caption("Modelo: TF-IDF (palabras + caracteres) + Regresión Logística · Scikit-Learn · "
           "Entrenado con reseñas de Amazon en español")
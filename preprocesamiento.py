"""Limpieza de texto compartida por el entrenamiento (Colab) y la app (Streamlit)."""
import html
import re

_URL = re.compile(r"https?://\S+|www\.\S+")
_MENCION = re.compile(r"@\w+")
_HTML = re.compile(r"<[^>]+>")
_RISA = re.compile(r"\b(?:[jJ][aAeEiIsS]){2,}\w*|\b(?:[hH][aA]){2,}\w*")  # jajaja, jsjsjs, jejeje
_REPETIDAS = re.compile(r"(\w)\1{2,}")       # "buenisimooooo" -> "buenisimo"
_NO_LETRA = re.compile(r"[^a-záéíóúüñ\s]")   # quita puntuación, números, emojis y símbolos
_ESPACIOS = re.compile(r"\s+")


def limpiar_texto(texto):
    t = html.unescape(str(texto))            # &amp; -> &
    t = _HTML.sub(" ", t)                    # etiquetas HTML
    t = _URL.sub(" ", t)                     # enlaces
    t = _MENCION.sub(" ", t)                 # @usuarios
    t = t.replace("#", " ").lower()          # hashtags: conserva la palabra
    t = _RISA.sub(" jaja ", t)               # normaliza risas
    t = _REPETIDAS.sub(r"\1", t)             # letras alargadas
    t = _NO_LETRA.sub(" ", t)
    return _ESPACIOS.sub(" ", t).strip()


def limpiar_lote(textos):
    """Versión vectorizada para usar con FunctionTransformer dentro del pipeline."""
    return [limpiar_texto(t) for t in textos]

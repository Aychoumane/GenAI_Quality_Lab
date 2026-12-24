
import streamlit as st

from config import (
    MODEL_A_PATH,
    MODEL_B_PATH,
    DEVICE
)

from services.model_loader import (
    load_model,
    load_thresholds
)

from pages.dataset_page import show_dataset_page
from pages.detection_page import show_detection_page


st.set_page_config(
    page_title="GenAI Quality Lab",
    layout="wide"
)

st.markdown(
    """
    <style>
        [data-testid="stSidebarNav"] {
            display: none;
        }
    </style>
    """,
    unsafe_allow_html=True
)

#st.title("GenAI Quality Lab")

st.markdown(
    """
    <h1 style="
        text-align: left;
        text-decoration: underline;
        text-underline-offset: 10px;
        text-decoration-color: #87CEFA;
    ">
        GenAI Quality Lab
    </h1>
    """,
    unsafe_allow_html=True
)

st.sidebar.title("Configuration")

model_choice = st.sidebar.selectbox(
    "Choisir le modèle",
    [
        "Scénario A - Images réelles uniquement",
        "Scénario B - Images réelles + VAE"
    ]
)

threshold_real, threshold_augmented = load_thresholds()

if model_choice.startswith("Scénario A"):

    model_path = MODEL_A_PATH
    threshold = threshold_real

else:

    model_path = MODEL_B_PATH
    threshold = threshold_augmented

model_name = model_choice

try:
    model = load_model(model_path)
    st.sidebar.success("Modèle chargé")

except Exception as e:
    model = None
    st.sidebar.error(str(e))


if threshold is None:
    st.error(
        "Seuil de validation absent. "
        "Veuillez sauvegarder les seuils expérimentaux."
    )

    threshold = None


tab1, tab2 = st.tabs([
    "📂 Exploration du dataset",
    "🔍 Détection d'anomalies"
])

with tab1:
    show_dataset_page()

with tab2:
    if model is not None and threshold is not None:
        show_detection_page(
            model,
            threshold,
            model_name
        )
    else:
        st.warning(
            "La détection est indisponible : "
            "modèle ou seuil manquant."
        )

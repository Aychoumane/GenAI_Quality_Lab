
import streamlit as st
from PIL import Image

from services.detector import (
    predict_anomaly,
    classify_anomaly
)

from services.report import generate_pdf_report


def show_detection_page(model, threshold, model_name):

    #st.header("🔍 Détection d'anomalies")

    st.write(
        "Importez une image de bouteille pour analyser "
        "la présence éventuelle d'une anomalie."
    )

    uploaded_file = st.file_uploader(
        "Importer une image",
        type=["jpg", "jpeg", "png", "bmp"]
    )

    if uploaded_file is None:
        st.info("Veuillez importer une image.")
        return

    try:
        image = Image.open(uploaded_file).convert("RGB")

    except Exception:
        st.error("Le fichier importé est une image invalide.")
        return

    st.image(
        image,
        caption=uploaded_file.name,
        width=350
    )

    if st.button("Analyser l'image", type="primary"):

        if model is None:
            st.error("Modèle indisponible.")
            return

        try:

            with st.spinner("Analyse en cours..."):

                result = predict_anomaly(model, image)

                score = result["score"]

                is_anomaly = classify_anomaly(
                    score,
                    threshold
                )

                if is_anomaly:
                    decision = "ANOMALIE DETECTEE"
                    st.error("⚠️ Anomalie détectée")
                else:
                    decision = "IMAGE NORMALE"
                    st.success("✅ Image normale")

                st.metric(
                    "Score d'anomalie",
                    f"{score:.6f}"
                )

                st.metric(
                    "Seuil",
                    f"{threshold:.6f}"
                )

                pdf = generate_pdf_report(
                    image,
                    uploaded_file.name,
                    decision,
                    score,
                    threshold,
                    model_name
                )

                st.download_button(
                    "📄 Télécharger le rapport PDF",
                    data=pdf,
                    file_name="rapport_anomalie.pdf",
                    mime="application/pdf"
                )

        except Exception as e:
            st.error(f"Erreur d'analyse : {e}")

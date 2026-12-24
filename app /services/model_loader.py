
import streamlit as st
import torch

from models.autoencoder import ConvAutoencoder
from config import (
    DEVICE,
    MODEL_A_PATH,
    MODEL_B_PATH,
    RESULTS_PATH
)


@st.cache_resource
def load_model(model_path):

    if not model_path.exists():
        raise FileNotFoundError(
            f"Modèle introuvable : {model_path}"
        )

    model = ConvAutoencoder().to(DEVICE)

    try:
        try:
            state_dict = torch.load(
                model_path,
                map_location=DEVICE,
                weights_only=True
            )
        except TypeError:
            state_dict = torch.load(
                model_path,
                map_location=DEVICE
            )

        model.load_state_dict(state_dict)
        model.eval()

        return model

    except Exception as e:
        raise RuntimeError(
            f"Erreur de chargement du modèle : {e}"
        )


def load_thresholds():

    if not RESULTS_PATH.exists():
        return None, None

    try:
        try:
            results = torch.load(
                RESULTS_PATH,
                map_location="cpu",
                weights_only=True
            )
        except TypeError:
            results = torch.load(
                RESULTS_PATH,
                map_location="cpu"
            )

        return (
            float(results["threshold_real"]),
            float(results["threshold_augmented"])
        )

    except Exception as e:
        raise RuntimeError(
            f"Erreur de lecture des seuils : {e}"
        )


def get_model_configuration(model_choice):

    if model_choice == "Scénario A - Images réelles uniquement":
        return MODEL_A_PATH, 0

    return MODEL_B_PATH, 1

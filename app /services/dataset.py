from pathlib import Path

import pandas as pd
import numpy as np
import streamlit as st


def resolve_image_path(path):

    path = str(path).replace("/content/", "")

    project_root = Path(__file__).resolve().parent.parent

    return project_root / path


@st.cache_data
def load_dataset(csv_path):

    if not Path(csv_path).exists():
        raise FileNotFoundError(
            f"CSV introuvable : {csv_path}"
        )

    df = pd.read_csv(csv_path)

    if not {"path", "defect"}.issubset(df.columns):
        raise ValueError(
            "Colonnes path et defect obligatoires."
        )

    df["resolved_path"] = df["path"].apply(
        resolve_image_path
    )

    df["status"] = np.where(
        df["defect"].astype(str).str.lower() == "good",
        "Bon état",
        "Défectueuse"
    )

    return df

import streamlit as st
import matplotlib.pyplot as plt

from PIL import Image

from config import PARTITION_DIR
from services.dataset import load_dataset


def show_dataset_page():

    split = st.selectbox(
        "Partition",
        ["train", "validation", "test"]
    )

    try:

        df = load_dataset(
            str(PARTITION_DIR / f"{split}.csv")
        )

        # Statistiques générales
        good = int((df["status"] == "Bon état").sum())
        defective = int(
            (df["status"] == "Défectueuse").sum()
        )

        col1, col2, col3 = st.columns(3)

        col1.metric("Total", len(df))
        col2.metric("Bon état", good)
        col3.metric("Défectueuses", defective)

        # Graphique de répartition
        fig, ax = plt.subplots()

        ax.bar(
            ["Bon état", "Défectueuse"],
            [good, defective]
        )

        ax.set_title("Répartition des images")
        ax.set_ylabel("Nombre d'images")

        st.pyplot(fig)
        plt.close(fig)

        st.divider()

        # Filtrage des images
        status = st.selectbox(
            "Filtrer les images",
            ["Toutes", "Bon état", "Défectueuse"]
        )

        if status != "Toutes":
            df = df[df["status"] == status]

        # Vérifier si des images correspondent au filtre
        if df.empty:

            st.warning(
                "Aucune image ne correspond à ce filtre."
            )

        else:

            # Nombre d'images à afficher
            max_images = min(60, len(df))
            default_images = min(12, max_images)

            n = st.slider(
                "Nombre d'images",
                min_value=1,
                max_value=max_images,
                value=default_images
            )

            # Affichage des images
            columns = st.columns(4)

            for i, (_, row) in enumerate(
                df.head(n).iterrows()
            ):

                with columns[i % 4]:

                    try:

                        image = Image.open(
                            row["resolved_path"]
                        ).convert("RGB")

                        st.image(
                            image,
                            caption=row["defect"],
                            use_container_width=True
                        )

                    except Exception:

                        st.warning(
                            f"Image inaccessible : {row['path']}"
                        )

    except Exception as e:

        st.error(f"Erreur dataset : {e}")

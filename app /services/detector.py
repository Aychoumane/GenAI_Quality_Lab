
import torch
import torch.nn.functional as F

from config import DEVICE, TRANSFORM


def predict_anomaly(model, image):

    try:
        image = image.convert("RGB")

        tensor = TRANSFORM(image).unsqueeze(0).to(DEVICE)

        model.eval()

        with torch.no_grad():

            reconstruction = model(tensor)

            error = F.mse_loss(
                reconstruction,
                tensor,
                reduction="mean"
            )

        score = float(error.item())

        return {
            "score": score,
            "is_anomaly": None
        }

    except Exception as e:
        raise RuntimeError(
            f"Erreur pendant la détection : {e}"
        )


def classify_anomaly(score, threshold):

    return score > threshold

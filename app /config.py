
from pathlib import Path
import torch
from torchvision import transforms

BASE_DIR = Path(__file__).parent

MODEL_DIR = BASE_DIR / "saved_models"
PARTITION_DIR = BASE_DIR / "partitions"

MODEL_A_PATH = MODEL_DIR / "anomaly_detector_real_only.pth"
MODEL_B_PATH = MODEL_DIR / "anomaly_detector_real_vae.pth"
RESULTS_PATH = MODEL_DIR / "experiment_results.pth"

DATASET_DIR = BASE_DIR / "data" / "bottle"

IMAGE_SIZE = 128

DEVICE = torch.device(
    "cuda" if torch.cuda.is_available() else "cpu"
)

TRANSFORM = transforms.Compose([
    transforms.Resize((IMAGE_SIZE, IMAGE_SIZE)),
    transforms.ToTensor()
])

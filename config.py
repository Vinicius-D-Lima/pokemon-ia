# config.py
import os
from pathlib import Path

# Diretórios base
BASE_DIR = Path(__file__).parent.absolute()
DATA_DIR = BASE_DIR / "data"
MODELS_DIR = BASE_DIR / "models"
LOGS_DIR = BASE_DIR / "logs"

# Configurações de dados
IMAGES_DIR = DATA_DIR / "images"
ANNOTATIONS_DIR = DATA_DIR / "annotations"
PROCESSED_DIR = DATA_DIR / "processed"

# Configurações YOLO
YOLO_CONFIG_DIR = MODELS_DIR / "yolo_config"
TRAINED_MODELS_DIR = MODELS_DIR / "trained"
YOLO_MODEL_SIZE = "yolov8n"  # n, s, m, l, x (nano a extra-large)

# Configurações PokéAPI
POKEAPI_BASE_URL = "https://pokeapi.co/api/v2"
POKEAPI_CACHE_DIR = DATA_DIR / "api_cache"
REQUEST_TIMEOUT = 10

# Configurações de captura de tela
SCREENSHOT_DELAY = 0.5
GAME_WINDOW_TITLE = "Pokemon"  # Ajustar conforme necessário

# Configurações de logging
LOG_LEVEL = "INFO"
LOG_FORMAT = "{time:YYYY-MM-DD HH:mm:ss} | {level} | {name}:{line} | {message}"

# Configurações de modelo
CONFIDENCE_THRESHOLD = 0.5
IOU_THRESHOLD = 0.4
MAX_DETECTIONS = 10

# Criar diretórios se não existirem
for directory in [DATA_DIR, MODELS_DIR, LOGS_DIR, IMAGES_DIR, 
                  ANNOTATIONS_DIR, PROCESSED_DIR, YOLO_CONFIG_DIR, 
                  TRAINED_MODELS_DIR, POKEAPI_CACHE_DIR]:
    directory.mkdir(parents=True, exist_ok=True)
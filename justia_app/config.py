# config.py
import os

# Rutas
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, 'data')
MODELS_DIR = os.path.join(BASE_DIR, 'models')
RESULTS_DIR = os.path.join(BASE_DIR, 'results')

# Crear directorios si no existen
os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(MODELS_DIR, exist_ok=True)
os.makedirs(RESULTS_DIR, exist_ok=True)

# Parámetros del modelo
MODEL_NAME = "dccuchile/bert-base-spanish-wwm-cased"
MAX_LENGTH = 128
BATCH_SIZE = 8
LEARNING_RATE = 2e-5
EPOCHS = 5
EARLY_STOPPING_PATIENCE = 2

# Categorías
CATEGORIES = ['penal', 'civil', 'laboral', 'familia', 'administrativo']
ID2LABEL = {i: label for i, label in enumerate(CATEGORIES)}
LABEL2ID = {label: i for i, label in enumerate(CATEGORIES)}

# Semilla para reproducibilidad
SEED = 42
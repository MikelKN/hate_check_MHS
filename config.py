# config.py
from pathlib import Path

# ── Paths ─────────────────────────────────────────────────────────────────────
PROJECT_ROOT = Path(__file__).parent
WORKING_DIR = PROJECT_ROOT / 'working_folder'

# Then navigate to your data
DATA_DIR   = WORKING_DIR / 'hate_check_mhs' / 'data'
OUTPUT_DIR = WORKING_DIR / 'hate_check_mhs' / 'outputs'

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
DATA_DIR.mkdir(parents=True, exist_ok=True)

# ── Dimensions ────────────────────────────────────────────────────────────────
DIMENSIONS = [
    'sentiment', 'respect', 'insult', 'humiliate', 'status',
    'dehumanize', 'violence', 'genocide', 'attack_defend', 'hatespeech'
]

ORDINAL_DIMS = DIMENSIONS[:-1]
BINARY_DIM   = 'hatespeech'

DEMOGRAPHICS = [
    
]


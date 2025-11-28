import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

# Configuration
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Chemin de la base de données (dans le même dossier)
BASE_DIR = Path(__file__).parent
DB_PATH = str(BASE_DIR / "medidiagnose.db")

# Configuration du chunking
CHUNK_SIZE = 500
OVERLAP = 50

# Modèles
EMBEDDING_MODEL = 'paraphrase-multilingual-MiniLM-L12-v2'
GROQ_MODEL = "llama-3.3-70b-versatile"

# Nom de la table
TABLE_NAME = "info_patients"

# Vérification
if not GROQ_API_KEY:
    raise ValueError("❌ GROQ_API_KEY non trouvée dans .env")

if not os.path.exists(DB_PATH):
    print(f"⚠️ ATTENTION: Base de données introuvable à: {DB_PATH}")
else:
    print(f"✅ Configuration OK")
    print(f"📂 Base: {DB_PATH}")
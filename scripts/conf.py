import logging
import os

from dotenv import load_dotenv

# Configurar el root logger una vez
logging.basicConfig(level=logging.INFO, format="[%(levelname)s] %(message)s")
logging.root.setLevel(logging.INFO)

load_dotenv()

TOKEN = os.getenv("GITHUB_API_TOKEN")
if not TOKEN:
    raise AssertionError("No GITHUB_API_TOKEN detected")
USERNAME = "MichaelSuarez0"

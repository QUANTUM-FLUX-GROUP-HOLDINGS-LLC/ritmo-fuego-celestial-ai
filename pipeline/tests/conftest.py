# conftest.py — hace importable pipeline/audio/watermark.py sin instalar el paquete
import sys
from pathlib import Path

AUDIO_DIR = Path(__file__).resolve().parent.parent / "audio"
sys.path.insert(0, str(AUDIO_DIR))

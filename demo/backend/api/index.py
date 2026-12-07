"""Punto di ingresso serverless per Vercel.

Vercel esegue le funzioni Python dalla cartella api/: espone l'applicazione
WSGI di Django come variabile `app`.
"""

import os
import sys
from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parent.parent
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "cfm.settings")

from cfm.wsgi import application  # noqa: E402

app = application

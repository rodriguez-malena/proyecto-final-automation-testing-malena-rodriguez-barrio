import logging
import pathlib
from datetime import datetime

CARPETA_LOGS = pathlib.Path(__file__).parent.parent / "logs"
CARPETA_LOGS.mkdir(exist_ok=True)

fecha_hora = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
archivo_log = CARPETA_LOGS / f"ejecucion_{fecha_hora}.log"

logger = logging.getLogger("saucedemo")
logger.setLevel(logging.INFO)

if not logger.handlers:
    manejador = logging.FileHandler(archivo_log, encoding="utf-8")
    manejador.setFormatter(logging.Formatter("%(asctime)s | %(levelname)-7s | %(message)s", "%H:%M:%S"))
    logger.addHandler(manejador)
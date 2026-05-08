import csv
from pathlib import Path
from datetime import datetime


BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"

DATA_DIR.mkdir(exist_ok=True)

DATA_FILE = DATA_DIR / "registros.csv"


def guardar_registro_csv(
    usuario,
    numero,
    resultado
):

    existe = DATA_FILE.exists()

    with open(
        DATA_FILE,
        mode="a",
        newline="",
        encoding="utf-8"
    ) as archivo:

        writer = csv.writer(archivo)

        if not existe:

            writer.writerow([
                "timestamp",
                "usuario",
                "numero",
                "resultado"
            ])

        writer.writerow([
            datetime.now().isoformat(),
            usuario,
            numero,
            resultado
        ])
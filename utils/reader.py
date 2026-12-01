import pathlib
import csv
import json

CARPETA_DATOS = pathlib.Path(__file__).parent.parent / "data"


def leer_usuarios_csv():
    """Lee los casos de login desde data/login.csv y los devuelve como lista de diccionarios."""
    with open(CARPETA_DATOS / "login.csv", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def leer_productos_json():
    """Lee los productos desde data/products.json y los devuelve como lista de diccionarios."""
    with open(CARPETA_DATOS / "products.json", encoding="utf-8") as file:
        return json.load(file)


if __name__ == "__main__":
    print(leer_usuarios_csv())
    print(leer_productos_json())

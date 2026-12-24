"""Comprueba el contenido del ZIP, las dimensiones y el recorrido sin extraer archivos."""
import csv
import math
from pathlib import Path
import struct
from zipfile import ZipFile

from recorrido import APERTURA, BIELA, P, Q, RADIO, posicion

BASE = Path(__file__).resolve().parent


def dimensiones(datos):
    n = struct.unpack_from("<I", datos, 80)[0]
    if not n or len(datos) != 84 + 50 * n:
        raise ValueError("STL binario incompleto")
    vertices = []
    for triangulo in struct.iter_unpack("<12fH", datos[84:]):
        for inicio in (3, 6, 9):
            punto = triangulo[inicio:inicio + 3]
            if not all(map(math.isfinite, punto)):
                raise ValueError("Coordenada no finita")
            vertices.append(punto)
    return [max(eje) - min(eje) for eje in zip(*vertices)]


def comprobar():
    with (BASE / "dimensiones.csv").open(encoding="utf-8-sig", newline="") as f:
        medidas = {fila[0] + ".stl": list(map(float, fila[1:]))
                   for fila in list(csv.reader(f))[1:]}
    with ZipFile(BASE / "mecanismo-STL.zip") as paquete:
        if len(paquete.namelist()) != 18 or set(paquete.namelist()) != set(medidas):
            raise ValueError("Inventario de piezas incorrecto")
        for nombre, esperadas in medidas.items():
            reales = dimensiones(paquete.read(nombre))
            if len(esperadas) != 3 or any(abs(a - b) > 0.01 for a, b in zip(reales, esperadas)):
                raise ValueError(f"Revisar dimensiones de {nombre}")
    for grados in range(APERTURA + 1):
        c, e = posicion(grados)
        for a, b, longitud in [(P, c, RADIO), (Q, e, RADIO), (c, e, BIELA)]:
            if not math.isclose(math.dist(a, b), longitud, abs_tol=1e-9):
                raise ValueError(f"Revisar geometría a {grados} grados")
    print(f"OK: {len(medidas)} STL, {APERTURA + 1} posiciones, biela de {BIELA:.4f} mm")


if __name__ == "__main__":
    comprobar()

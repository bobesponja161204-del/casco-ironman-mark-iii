"""Cinemática plana del mecanismo Mark III. Longitudes en mm y ángulos en grados."""
import csv
import math
import sys

P = (88.0, 26.0)    # Pivote de la careta en el plano YZ
Q = (92.0, -50.0)   # Eje del servo
RADIO = 10.0
FASE = 225.0
APERTURA = 64
BIELA = math.dist(P, Q)


def posicion(grados):
    """Devuelve los dos centros móviles de una biela para la apertura indicada."""
    if not 0 <= grados <= APERTURA:
        raise ValueError("La apertura debe estar entre 0 y 64 grados")
    angulo = math.radians(FASE - grados)
    dy = RADIO * math.cos(angulo)
    dz = RADIO * math.sin(angulo)
    c = (P[0] + dy, P[1] + dz)
    e = (Q[0] + dy, Q[1] + dz)
    return c, e


def barrido(salida):
    tabla = csv.writer(salida, lineterminator="\n")
    tabla.writerow(["apertura_deg", "C_y", "C_z", "E_y", "E_z", "biela_mm"])
    for grados in range(APERTURA + 1):
        c, e = posicion(grados)
        longitud = math.dist(c, e)
        if not math.isclose(longitud, BIELA, abs_tol=1e-9):
            raise ArithmeticError(f"Longitud de biela incorrecta a {grados} grados")
        tabla.writerow([grados, *(f"{x:.4f}" for x in (*c, *e, longitud))])


if __name__ == "__main__":
    barrido(sys.stdout)

"""Capítulo 22, apartado 1: dónde acaba cada punto que no se escapa (cada cuántos turnos se repite)."""
for c in (-0.5+0j, 0.3+0.5j, -1+0j, 0.36+0.1j):
    z, camino = 0, []
    for _ in range(3000):
        z = z * z + c; camino.append(z)
    print(c, "se repite cada", next(p for p in range(1, 60) if abs(camino[-1] - camino[-1 - p]) < 1e-6))

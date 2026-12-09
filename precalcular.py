"""Calcula y guarda el modelo para que la web arranque rápido.

Render lo ejecuta una vez al construir la web (ver render.yaml). Tú también puedes
ejecutarlo en tu ordenador:  python precalcular.py
"""
import time

inicio = time.time()
import app  # noqa: E402,F401  (al importarla se calcula y se guarda cache/evaluaciones.pkl)

print(f"Listo: método en uso = {app.metodo_elegido}. Tardó {time.time() - inicio:.0f} s.")
"""
Archivo integrador generado automaticamente
Directorio: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\riego\control
Fecha: 2025-10-22 00:34:38
Total de archivos integrados: 2
"""

# ================================================================================
# ARCHIVO 1/2: __init__.py
# Ruta: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\riego\control\__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/2: control_riego_task.py
# Ruta: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\riego\control\control_riego_task.py
# ================================================================================

from python_forestacion.patrones.observer.observer import Observer
from constante import TEMP_MIN_RIEGO, TEMP_MAX_RIEGO, HUMEDAD_MAX_RIEGO
class ControlRiegoTask(Observer):
    def __init__(self):
        self.temperatura = None
        self.humedad = None
        self.riego_activado = False
    def actualizar(self, observable, *args, **kwargs):
        tipo = getattr(observable, "tipo", None)
        valor = kwargs.get("valor")
        if tipo == "temperatura":
            self.temperatura = valor
        elif tipo == "humedad":
            self.humedad = valor
        self._evaluar_riego()
    def _evaluar_riego(self):
        if self.temperatura is None or self.humedad is None:
            return
        self.riego_activado = (TEMP_MIN_RIEGO <= self.temperatura <= TEMP_MAX_RIEGO) and (self.humedad < HUMEDAD_MAX_RIEGO)
    def estado_riego(self) -> str:
        estado = "ACTIVADO" if self.riego_activado else "en reposo"
        return f"Riego {estado} | Temp: {self.temperatura}°C | Humedad: {self.humedad}%"



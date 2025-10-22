"""
Archivo integrador generado automaticamente
Directorio: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\patrones\observer\eventos
Fecha: 2025-10-22 00:34:38
Total de archivos integrados: 2
"""

# ================================================================================
# ARCHIVO 1/2: __init__.py
# Ruta: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\patrones\observer\eventos\__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/2: evento_sensor.py
# Ruta: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\patrones\observer\eventos\evento_sensor.py
# ================================================================================

from python_forestacion.patrones.observer.observable import Observable
class EventoSensor(Observable):
    def __init__(self, tipo: str):
        super().__init__()
        self.tipo = tipo
        self.valor: float | None = None
    def actualizar_valor(self, nuevo_valor: float):
        self.valor = nuevo_valor
        self.notificar(valor=nuevo_valor)



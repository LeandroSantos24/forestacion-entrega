"""
Archivo integrador generado automaticamente
Directorio: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\riego\sensores
Fecha: 2025-10-22 00:34:38
Total de archivos integrados: 3
"""

# ================================================================================
# ARCHIVO 1/3: __init__.py
# Ruta: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\riego\sensores\__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/3: humedad_reader_task.py
# Ruta: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\riego\sensores\humedad_reader_task.py
# ================================================================================

import random
from python_forestacion.patrones.observer.eventos.evento_sensor import EventoSensor
class HumedadReaderTask(EventoSensor):
    def __init__(self):
        super().__init__("humedad")
    def leer_humedad(self) -> float:
        valor = round(random.uniform(10, 80), 2)
        self.actualizar_valor(valor)
        return valor


# ================================================================================
# ARCHIVO 3/3: temperatura_reader_task.py
# Ruta: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\riego\sensores\temperatura_reader_task.py
# ================================================================================

import random
from python_forestacion.patrones.observer.eventos.evento_sensor import EventoSensor
class TemperaturaReaderTask(EventoSensor):
    def __init__(self):
        super().__init__("temperatura")
    def leer_temperatura(self) -> float:
        valor = round(random.uniform(5, 40), 2)
        self.actualizar_valor(valor)
        return valor



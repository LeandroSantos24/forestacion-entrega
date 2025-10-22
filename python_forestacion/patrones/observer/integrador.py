"""
Archivo integrador generado automaticamente
Directorio: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\patrones\observer
Fecha: 2025-10-22 00:34:38
Total de archivos integrados: 2
"""

# ================================================================================
# ARCHIVO 1/2: observable.py
# Ruta: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\patrones\observer\observable.py
# ================================================================================

class Observable:
    def __init__(self):
        self._observadores = []
    def agregar_observador(self, observador):
        if observador not in self._observadores:
            self._observadores.append(observador)
    def eliminar_observador(self, observador):
        if observador in self._observadores:
            self._observadores.remove(observador)
    def notificar(self, *args, **kwargs):
        for obs in list(self._observadores):
            obs.actualizar(self, *args, **kwargs)


# ================================================================================
# ARCHIVO 2/2: observer.py
# Ruta: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\patrones\observer\observer.py
# ================================================================================

from abc import ABC, abstractmethod
class Observer(ABC):
    @abstractmethod
    def actualizar(self, observable, *args, **kwargs):
        ...



import os, pickle
from constante import DIRECTORIO_DATA, EXTENSION_DATA
from python_forestacion.excepciones.persistencia_exception import PersistenciaException
class Paquete:
    def __init__(self, ruta_base: str = DIRECTORIO_DATA):
        self._ruta_base = ruta_base
        os.makedirs(self._ruta_base, exist_ok=True)
    def _ruta(self, nombre_archivo: str) -> str:
        return os.path.join(self._ruta_base, f"{nombre_archivo}{EXTENSION_DATA}")
    def guardar(self, objeto, nombre_archivo: str):
        try:
            with open(self._ruta(nombre_archivo), "wb") as f:
                pickle.dump(objeto, f)
        except Exception as e:
            raise PersistenciaException(str(e))
    def cargar(self, nombre_archivo: str):
        try:
            with open(self._ruta(nombre_archivo), "rb") as f:
                return pickle.load(f)
        except FileNotFoundError:
            raise PersistenciaException(f"El archivo {nombre_archivo}{EXTENSION_DATA} no existe.")
        except Exception as e:
            raise PersistenciaException(str(e))

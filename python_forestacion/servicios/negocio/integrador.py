"""
Archivo integrador generado automaticamente
Directorio: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\servicios\negocio
Fecha: 2025-10-22 00:34:38
Total de archivos integrados: 3
"""

# ================================================================================
# ARCHIVO 1/3: __init__.py
# Ruta: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\servicios\negocio\__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/3: fincas_service.py
# Ruta: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\servicios\negocio\fincas_service.py
# ================================================================================

from python_forestacion.Entidades.terrenos.tierra import Tierra
from python_forestacion.Entidades.terrenos.plantacion import Plantacion
from python_forestacion.Entidades.terrenos.registro_forestal import RegistroForestal
from python_forestacion.servicios.terrenos.tierra_service import TierraService
from python_forestacion.servicios.terrenos.plantacion_service import PlantacionService
from python_forestacion.servicios.terrenos.registro_forestal_service import RegistroForestalService
class FincasService:
    def __init__(self):
        self._tierra_service = TierraService()
        self._plantacion_service = PlantacionService()
        self._registro_service = RegistroForestalService(RegistroForestal())
    def crear_finca(self, id_padron: int, superficie: float, domicilio: str, nombre_plantacion: str) -> Tierra:
        tierra = Tierra(id_padron, superficie, domicilio, nombre_plantacion)
        plantacion = Plantacion(nombre_plantacion, superficie, agua_disponible=100.0)
        tierra.set_plantacion(plantacion)
        self._tierra_service.registrar_tierra(tierra)
        self._plantacion_service.registrar_plantacion(plantacion)
        self._registro_service.agregar_plantacion(plantacion)
        return tierra
    def listar_tierras(self):
        return self._tierra_service.listar_tierras()
    def listar_plantaciones(self):
        return self._registro_service.listar_todas()
    def buscar_plantacion(self, nombre: str):
        return self._registro_service.buscar_plantacion(nombre)
    def eliminar_finca(self, nombre_plantacion: str) -> bool:
        return self._registro_service.eliminar_plantacion(nombre_plantacion)
    def obtener_registro(self) -> RegistroForestal:
        return self._registro_service.obtener_registro()


# ================================================================================
# ARCHIVO 3/3: paquete.py
# Ruta: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\servicios\negocio\paquete.py
# ================================================================================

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



"""
Archivo integrador generado automaticamente
Directorio: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\servicios\terrenos
Fecha: 2025-10-22 00:34:38
Total de archivos integrados: 4
"""

# ================================================================================
# ARCHIVO 1/4: __init__.py
# Ruta: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\servicios\terrenos\__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/4: plantacion_service.py
# Ruta: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\servicios\terrenos\plantacion_service.py
# ================================================================================

from python_forestacion.Entidades.terrenos.plantacion import Plantacion
from python_forestacion.excepciones.agua_agotada_exception import AguaAgotadaException
from python_forestacion.excepciones.superficie_insuficiente_exception import SuperficieInsuficienteException
class PlantacionService:
    def __init__(self):
        self._plantaciones: dict[str, Plantacion] = {}
    def registrar_plantacion(self, plantacion: Plantacion):
        if plantacion.superficie <= 0:
            raise SuperficieInsuficienteException()
        self._plantaciones[plantacion.nombre] = plantacion
    def regar(self, nombre: str, cantidad: float):
        plant = self._plantaciones.get(nombre)
        if not plant:
            return False
        if cantidad > plant.agua_disponible:
            raise AguaAgotadaException()
        plant.agua_disponible -= cantidad
        return True
    def listar(self) -> list[Plantacion]:
        return list(self._plantaciones.values())


# ================================================================================
# ARCHIVO 3/4: registro_forestal_service.py
# Ruta: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\servicios\terrenos\registro_forestal_service.py
# ================================================================================

from python_forestacion.Entidades.terrenos.registro_forestal import RegistroForestal
from python_forestacion.Entidades.terrenos.plantacion import Plantacion
class RegistroForestalService:
    def __init__(self, registro: RegistroForestal | None = None):
        self._registro = registro or RegistroForestal()
    def agregar_plantacion(self, plantacion: Plantacion):
        self._registro.agregar_plantacion(plantacion)
    def eliminar_plantacion(self, nombre: str) -> bool:
        return self._registro.eliminar_plantacion(nombre)
    def buscar_plantacion(self, nombre: str):
        return self._registro.buscar_plantacion(nombre)
    def listar_todas(self):
        return self._registro.listar_todas()
    def obtener_registro(self) -> RegistroForestal:
        return self._registro


# ================================================================================
# ARCHIVO 4/4: tierra_service.py
# Ruta: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\servicios\terrenos\tierra_service.py
# ================================================================================

from python_forestacion.Entidades.terrenos.tierra import Tierra
from python_forestacion.excepciones.superficie_insuficiente_exception import SuperficieInsuficienteException
class TierraService:
    def __init__(self):
        self._tierras: dict[int, Tierra] = {}
    def registrar_tierra(self, tierra: Tierra):
        if tierra.superficie <= 0:
            raise SuperficieInsuficienteException()
        self._tierras[tierra.id_padron] = tierra
    def listar_tierras(self) -> list[Tierra]:
        return list(self._tierras.values())
    def obtener(self, id_padron: int) -> Tierra | None:
        return self._tierras.get(id_padron)



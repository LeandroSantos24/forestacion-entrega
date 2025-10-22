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

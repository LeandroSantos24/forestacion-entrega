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

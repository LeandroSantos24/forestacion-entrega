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

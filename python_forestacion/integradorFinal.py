"""
INTEGRADOR FINAL - CONSOLIDACION COMPLETA DEL PROYECTO
============================================================================
Directorio raiz: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion
Fecha de generacion: 2025-10-22 00:34:38
Total de archivos integrados: 31
Total de directorios procesados: 10
============================================================================
"""

# ==============================================================================
# TABLA DE CONTENIDOS
# ==============================================================================

# DIRECTORIO: .
#   1. __init__.py
#
# DIRECTORIO: Entidades\terrenos
#   2. __init__.py
#   3. plantacion.py
#   4. registro_forestal.py
#   5. tierra.py
#
# DIRECTORIO: excepciones
#   6. __init__.py
#   7. agua_agotada_exception.py
#   8. forestacion_exception.py
#   9. mensajes_exception.py
#   10. persistencia_exception.py
#   11. superficie_insuficiente_exception.py
#
# DIRECTORIO: patrones\observer
#   12. observable.py
#   13. observer.py
#
# DIRECTORIO: patrones\observer\eventos
#   14. __init__.py
#   15. evento_sensor.py
#
# DIRECTORIO: riego\control
#   16. __init__.py
#   17. control_riego_task.py
#
# DIRECTORIO: riego\sensores
#   18. __init__.py
#   19. humedad_reader_task.py
#   20. temperatura_reader_task.py
#
# DIRECTORIO: servicios\negocio
#   21. __init__.py
#   22. fincas_service.py
#   23. paquete.py
#
# DIRECTORIO: servicios\terrenos
#   24. __init__.py
#   25. plantacion_service.py
#   26. registro_forestal_service.py
#   27. tierra_service.py
#
# DIRECTORIO: tests
#   28. __init__.py
#   29. test_excepciones.py
#   30. test_fincas_service.py
#   31. test_riego.py
#



################################################################################
# DIRECTORIO: .
################################################################################

# ==============================================================================
# ARCHIVO 1/31: __init__.py
# Directorio: .
# Ruta completa: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\__init__.py
# ==============================================================================




################################################################################
# DIRECTORIO: Entidades\terrenos
################################################################################

# ==============================================================================
# ARCHIVO 2/31: __init__.py
# Directorio: Entidades\terrenos
# Ruta completa: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\Entidades\terrenos\__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 3/31: plantacion.py
# Directorio: Entidades\terrenos
# Ruta completa: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\Entidades\terrenos\plantacion.py
# ==============================================================================

class Plantacion:
    """Conjunto de cultivos dentro de una tierra."""
    def __init__(self, nombre: str, superficie: float, agua_disponible: float):
        self.nombre = nombre
        self.superficie = superficie
        self.agua_disponible = agua_disponible
        self.cultivos: list = []
    def agregar_cultivo(self, cultivo) -> None:
        if getattr(cultivo, "superficie", 0) > self.superficie:
            raise ValueError("Superficie insuficiente para agregar el cultivo.")
        self.cultivos.append(cultivo)
    def regar_todos(self, cantidad: float) -> None:
        if cantidad > self.agua_disponible:
            raise ValueError("Agua insuficiente en la plantación.")
        for cultivo in self.cultivos:
            if hasattr(cultivo, "absorber_agua"):
                cultivo.absorber_agua(cantidad)
        self.agua_disponible -= cantidad


# ==============================================================================
# ARCHIVO 4/31: registro_forestal.py
# Directorio: Entidades\terrenos
# Ruta completa: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\Entidades\terrenos\registro_forestal.py
# ==============================================================================

from python_forestacion.Entidades.terrenos.plantacion import Plantacion

class RegistroForestal:
    """Registro centralizado de todas las plantaciones."""
    def __init__(self):
        self._plantaciones: dict[str, Plantacion] = {}
    def agregar_plantacion(self, plantacion: Plantacion) -> None:
        self._plantaciones[plantacion.nombre] = plantacion
    def listar_todas(self) -> list[Plantacion]:
        return list(self._plantaciones.values())
    def buscar_plantacion(self, nombre: str) -> Plantacion | None:
        return self._plantaciones.get(nombre)
    def eliminar_plantacion(self, nombre: str) -> bool:
        if nombre in self._plantaciones:
            del self._plantaciones[nombre]
            return True
        return False


# ==============================================================================
# ARCHIVO 5/31: tierra.py
# Directorio: Entidades\terrenos
# Ruta completa: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\Entidades\terrenos\tierra.py
# ==============================================================================

from python_forestacion.Entidades.terrenos.plantacion import Plantacion

class Tierra:
    """Representa un terreno agrícola (unidad catastral)."""
    def __init__(self, id_padron: int, superficie: float, domicilio: str, nombre_plantacion: str):
        self.id_padron = id_padron
        self.superficie = superficie
        self.domicilio = domicilio
        self.nombre_plantacion = nombre_plantacion
        self.plantacion: Plantacion | None = None
    def set_plantacion(self, plantacion: Plantacion) -> None:
        self.plantacion = plantacion
    def __str__(self) -> str:
        return f"Tierra {self.id_padron} ({self.superficie} m², {self.domicilio})"



################################################################################
# DIRECTORIO: excepciones
################################################################################

# ==============================================================================
# ARCHIVO 6/31: __init__.py
# Directorio: excepciones
# Ruta completa: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\excepciones\__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 7/31: agua_agotada_exception.py
# Directorio: excepciones
# Ruta completa: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\excepciones\agua_agotada_exception.py
# ==============================================================================

from python_forestacion.excepciones.forestacion_exception import ForestacionException
from python_forestacion.excepciones.mensajes_exception import MENSAJE_AGUA

class AguaAgotadaException(ForestacionException):
    def __init__(self):
        super().__init__(MENSAJE_AGUA)


# ==============================================================================
# ARCHIVO 8/31: forestacion_exception.py
# Directorio: excepciones
# Ruta completa: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\excepciones\forestacion_exception.py
# ==============================================================================

class ForestacionException(Exception):
    """Excepción base con prefijo estándar del sistema."""
    def __init__(self, mensaje: str = "Error en PythonForestal"):
        if "[PythonForestal]" not in mensaje:
            mensaje = f"[PythonForestal] {mensaje}"
        super().__init__(mensaje)


# ==============================================================================
# ARCHIVO 9/31: mensajes_exception.py
# Directorio: excepciones
# Ruta completa: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\excepciones\mensajes_exception.py
# ==============================================================================

MENSAJE_SUPERFICIE = "La superficie disponible es insuficiente para agregar el cultivo."
MENSAJE_AGUA = "El agua disponible en la plantación se ha agotado."
MENSAJE_PERSISTENCIA = "Error al guardar o recuperar datos del sistema."


# ==============================================================================
# ARCHIVO 10/31: persistencia_exception.py
# Directorio: excepciones
# Ruta completa: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\excepciones\persistencia_exception.py
# ==============================================================================

from python_forestacion.excepciones.forestacion_exception import ForestacionException
from python_forestacion.excepciones.mensajes_exception import MENSAJE_PERSISTENCIA

class PersistenciaException(ForestacionException):
    def __init__(self, detalle: str | None = None):
        mensaje = MENSAJE_PERSISTENCIA
        if detalle:
            mensaje += f" Detalle: {detalle}"
        super().__init__(mensaje)


# ==============================================================================
# ARCHIVO 11/31: superficie_insuficiente_exception.py
# Directorio: excepciones
# Ruta completa: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\excepciones\superficie_insuficiente_exception.py
# ==============================================================================

from python_forestacion.excepciones.forestacion_exception import ForestacionException
from python_forestacion.excepciones.mensajes_exception import MENSAJE_SUPERFICIE

class SuperficieInsuficienteException(ForestacionException):
    def __init__(self):
        super().__init__(MENSAJE_SUPERFICIE)



################################################################################
# DIRECTORIO: patrones\observer
################################################################################

# ==============================================================================
# ARCHIVO 12/31: observable.py
# Directorio: patrones\observer
# Ruta completa: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\patrones\observer\observable.py
# ==============================================================================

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


# ==============================================================================
# ARCHIVO 13/31: observer.py
# Directorio: patrones\observer
# Ruta completa: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\patrones\observer\observer.py
# ==============================================================================

from abc import ABC, abstractmethod
class Observer(ABC):
    @abstractmethod
    def actualizar(self, observable, *args, **kwargs):
        ...



################################################################################
# DIRECTORIO: patrones\observer\eventos
################################################################################

# ==============================================================================
# ARCHIVO 14/31: __init__.py
# Directorio: patrones\observer\eventos
# Ruta completa: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\patrones\observer\eventos\__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 15/31: evento_sensor.py
# Directorio: patrones\observer\eventos
# Ruta completa: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\patrones\observer\eventos\evento_sensor.py
# ==============================================================================

from python_forestacion.patrones.observer.observable import Observable
class EventoSensor(Observable):
    def __init__(self, tipo: str):
        super().__init__()
        self.tipo = tipo
        self.valor: float | None = None
    def actualizar_valor(self, nuevo_valor: float):
        self.valor = nuevo_valor
        self.notificar(valor=nuevo_valor)



################################################################################
# DIRECTORIO: riego\control
################################################################################

# ==============================================================================
# ARCHIVO 16/31: __init__.py
# Directorio: riego\control
# Ruta completa: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\riego\control\__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 17/31: control_riego_task.py
# Directorio: riego\control
# Ruta completa: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\riego\control\control_riego_task.py
# ==============================================================================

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



################################################################################
# DIRECTORIO: riego\sensores
################################################################################

# ==============================================================================
# ARCHIVO 18/31: __init__.py
# Directorio: riego\sensores
# Ruta completa: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\riego\sensores\__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 19/31: humedad_reader_task.py
# Directorio: riego\sensores
# Ruta completa: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\riego\sensores\humedad_reader_task.py
# ==============================================================================

import random
from python_forestacion.patrones.observer.eventos.evento_sensor import EventoSensor
class HumedadReaderTask(EventoSensor):
    def __init__(self):
        super().__init__("humedad")
    def leer_humedad(self) -> float:
        valor = round(random.uniform(10, 80), 2)
        self.actualizar_valor(valor)
        return valor


# ==============================================================================
# ARCHIVO 20/31: temperatura_reader_task.py
# Directorio: riego\sensores
# Ruta completa: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\riego\sensores\temperatura_reader_task.py
# ==============================================================================

import random
from python_forestacion.patrones.observer.eventos.evento_sensor import EventoSensor
class TemperaturaReaderTask(EventoSensor):
    def __init__(self):
        super().__init__("temperatura")
    def leer_temperatura(self) -> float:
        valor = round(random.uniform(5, 40), 2)
        self.actualizar_valor(valor)
        return valor



################################################################################
# DIRECTORIO: servicios\negocio
################################################################################

# ==============================================================================
# ARCHIVO 21/31: __init__.py
# Directorio: servicios\negocio
# Ruta completa: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\servicios\negocio\__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 22/31: fincas_service.py
# Directorio: servicios\negocio
# Ruta completa: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\servicios\negocio\fincas_service.py
# ==============================================================================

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


# ==============================================================================
# ARCHIVO 23/31: paquete.py
# Directorio: servicios\negocio
# Ruta completa: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\servicios\negocio\paquete.py
# ==============================================================================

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



################################################################################
# DIRECTORIO: servicios\terrenos
################################################################################

# ==============================================================================
# ARCHIVO 24/31: __init__.py
# Directorio: servicios\terrenos
# Ruta completa: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\servicios\terrenos\__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 25/31: plantacion_service.py
# Directorio: servicios\terrenos
# Ruta completa: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\servicios\terrenos\plantacion_service.py
# ==============================================================================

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


# ==============================================================================
# ARCHIVO 26/31: registro_forestal_service.py
# Directorio: servicios\terrenos
# Ruta completa: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\servicios\terrenos\registro_forestal_service.py
# ==============================================================================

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


# ==============================================================================
# ARCHIVO 27/31: tierra_service.py
# Directorio: servicios\terrenos
# Ruta completa: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\servicios\terrenos\tierra_service.py
# ==============================================================================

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



################################################################################
# DIRECTORIO: tests
################################################################################

# ==============================================================================
# ARCHIVO 28/31: __init__.py
# Directorio: tests
# Ruta completa: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\tests\__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 29/31: test_excepciones.py
# Directorio: tests
# Ruta completa: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\tests\test_excepciones.py
# ==============================================================================

from python_forestacion.excepciones.superficie_insuficiente_exception import SuperficieInsuficienteException
from python_forestacion.excepciones.agua_agotada_exception import AguaAgotadaException
from python_forestacion.excepciones.persistencia_exception import PersistenciaException
def prefijo_ok(msg): return msg.startswith("[PythonForestal] ")
def test_superficie_exception_mensaje():
    e = str(SuperficieInsuficienteException()); assert prefijo_ok(e) and "superficie" in e.lower()
def test_agua_exception_mensaje():
    e = str(AguaAgotadaException()); assert prefijo_ok(e) and "agua" in e.lower()
def test_persistencia_exception_mensaje():
    e = str(PersistenciaException("prueba")); assert prefijo_ok(e) and ("error" in e.lower() or "persisten" in e.lower())


# ==============================================================================
# ARCHIVO 30/31: test_fincas_service.py
# Directorio: tests
# Ruta completa: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\tests\test_fincas_service.py
# ==============================================================================

from python_forestacion.servicios.negocio.fincas_service import FincasService
def test_crear_listar_buscar_eliminar_finca():
    svc = FincasService()
    t = svc.crear_finca(1, 50.0, "Ruta 7", "Finca Demo")
    assert t.id_padron == 1 and t.plantacion is not None
    assert any(p.nombre == "Finca Demo" for p in svc.listar_plantaciones())
    assert svc.buscar_plantacion("Finca Demo") is not None
    assert svc.eliminar_finca("Finca Demo") is True
    assert svc.buscar_plantacion("Finca Demo") is None


# ==============================================================================
# ARCHIVO 31/31: test_riego.py
# Directorio: tests
# Ruta completa: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\tests\test_riego.py
# ==============================================================================

from python_forestacion.riego.sensores.temperatura_reader_task import TemperaturaReaderTask
from python_forestacion.riego.sensores.humedad_reader_task import HumedadReaderTask
from python_forestacion.riego.control.control_riego_task import ControlRiegoTask
from constante import TEMP_MIN_RIEGO, TEMP_MAX_RIEGO, HUMEDAD_MAX_RIEGO
def test_riego_activa_y_apaga_por_umbral():
    temp = TemperaturaReaderTask(); hum = HumedadReaderTask(); ctrl = ControlRiegoTask()
    temp.agregar_observador(ctrl); hum.agregar_observador(ctrl)
    temp.actualizar_valor((TEMP_MIN_RIEGO + TEMP_MAX_RIEGO) / 2); hum.actualizar_valor(HUMEDAD_MAX_RIEGO - 1)
    assert ctrl.riego_activado is True
    hum.actualizar_valor(HUMEDAD_MAX_RIEGO + 5); assert ctrl.riego_activado is False



################################################################################
# FIN DEL INTEGRADOR FINAL
# Total de archivos: 31
# Generado: 2025-10-22 00:34:38
################################################################################


#Main Profe

from python_forestacion.riego.sensores.temperatura_reader_task import TemperaturaReaderTask
from python_forestacion.riego.sensores.humedad_reader_task import HumedadReaderTask
from python_forestacion.riego.control.control_riego_task import ControlRiegoTask

def run_demo():
    temp = TemperaturaReaderTask()
    hum = HumedadReaderTask()
    ctrl = ControlRiegoTask()

    temp.agregar_observador(ctrl)
    hum.agregar_observador(ctrl)

    for _ in range(5):
        t = temp.leer_temperatura()
        h = hum.leer_humedad()
        print(f"Mediciones -> T:{t}°C  H:{h}%")
        print(ctrl.estado_riego())

if __name__ == "__main__":
    run_demo()

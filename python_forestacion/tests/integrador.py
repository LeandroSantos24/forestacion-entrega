"""
Archivo integrador generado automaticamente
Directorio: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\tests
Fecha: 2025-10-22 00:34:38
Total de archivos integrados: 4
"""

# ================================================================================
# ARCHIVO 1/4: __init__.py
# Ruta: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\tests\__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/4: test_excepciones.py
# Ruta: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\tests\test_excepciones.py
# ================================================================================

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


# ================================================================================
# ARCHIVO 3/4: test_fincas_service.py
# Ruta: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\tests\test_fincas_service.py
# ================================================================================

from python_forestacion.servicios.negocio.fincas_service import FincasService
def test_crear_listar_buscar_eliminar_finca():
    svc = FincasService()
    t = svc.crear_finca(1, 50.0, "Ruta 7", "Finca Demo")
    assert t.id_padron == 1 and t.plantacion is not None
    assert any(p.nombre == "Finca Demo" for p in svc.listar_plantaciones())
    assert svc.buscar_plantacion("Finca Demo") is not None
    assert svc.eliminar_finca("Finca Demo") is True
    assert svc.buscar_plantacion("Finca Demo") is None


# ================================================================================
# ARCHIVO 4/4: test_riego.py
# Ruta: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\tests\test_riego.py
# ================================================================================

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



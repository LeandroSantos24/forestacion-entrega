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

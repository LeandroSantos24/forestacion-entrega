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

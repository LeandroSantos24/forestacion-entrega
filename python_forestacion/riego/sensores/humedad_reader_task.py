import random
from python_forestacion.patrones.observer.eventos.evento_sensor import EventoSensor
class HumedadReaderTask(EventoSensor):
    def __init__(self):
        super().__init__("humedad")
    def leer_humedad(self) -> float:
        valor = round(random.uniform(10, 80), 2)
        self.actualizar_valor(valor)
        return valor

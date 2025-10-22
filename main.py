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

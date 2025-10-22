from python_forestacion.excepciones.forestacion_exception import ForestacionException
from python_forestacion.excepciones.mensajes_exception import MENSAJE_PERSISTENCIA

class PersistenciaException(ForestacionException):
    def __init__(self, detalle: str | None = None):
        mensaje = MENSAJE_PERSISTENCIA
        if detalle:
            mensaje += f" Detalle: {detalle}"
        super().__init__(mensaje)

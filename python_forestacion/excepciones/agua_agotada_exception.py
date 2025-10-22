from python_forestacion.excepciones.forestacion_exception import ForestacionException
from python_forestacion.excepciones.mensajes_exception import MENSAJE_AGUA

class AguaAgotadaException(ForestacionException):
    def __init__(self):
        super().__init__(MENSAJE_AGUA)

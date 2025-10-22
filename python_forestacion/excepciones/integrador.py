"""
Archivo integrador generado automaticamente
Directorio: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\excepciones
Fecha: 2025-10-22 00:34:38
Total de archivos integrados: 6
"""

# ================================================================================
# ARCHIVO 1/6: __init__.py
# Ruta: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\excepciones\__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/6: agua_agotada_exception.py
# Ruta: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\excepciones\agua_agotada_exception.py
# ================================================================================

from python_forestacion.excepciones.forestacion_exception import ForestacionException
from python_forestacion.excepciones.mensajes_exception import MENSAJE_AGUA

class AguaAgotadaException(ForestacionException):
    def __init__(self):
        super().__init__(MENSAJE_AGUA)


# ================================================================================
# ARCHIVO 3/6: forestacion_exception.py
# Ruta: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\excepciones\forestacion_exception.py
# ================================================================================

class ForestacionException(Exception):
    """Excepción base con prefijo estándar del sistema."""
    def __init__(self, mensaje: str = "Error en PythonForestal"):
        if "[PythonForestal]" not in mensaje:
            mensaje = f"[PythonForestal] {mensaje}"
        super().__init__(mensaje)


# ================================================================================
# ARCHIVO 4/6: mensajes_exception.py
# Ruta: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\excepciones\mensajes_exception.py
# ================================================================================

MENSAJE_SUPERFICIE = "La superficie disponible es insuficiente para agregar el cultivo."
MENSAJE_AGUA = "El agua disponible en la plantación se ha agotado."
MENSAJE_PERSISTENCIA = "Error al guardar o recuperar datos del sistema."


# ================================================================================
# ARCHIVO 5/6: persistencia_exception.py
# Ruta: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\excepciones\persistencia_exception.py
# ================================================================================

from python_forestacion.excepciones.forestacion_exception import ForestacionException
from python_forestacion.excepciones.mensajes_exception import MENSAJE_PERSISTENCIA

class PersistenciaException(ForestacionException):
    def __init__(self, detalle: str | None = None):
        mensaje = MENSAJE_PERSISTENCIA
        if detalle:
            mensaje += f" Detalle: {detalle}"
        super().__init__(mensaje)


# ================================================================================
# ARCHIVO 6/6: superficie_insuficiente_exception.py
# Ruta: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\excepciones\superficie_insuficiente_exception.py
# ================================================================================

from python_forestacion.excepciones.forestacion_exception import ForestacionException
from python_forestacion.excepciones.mensajes_exception import MENSAJE_SUPERFICIE

class SuperficieInsuficienteException(ForestacionException):
    def __init__(self):
        super().__init__(MENSAJE_SUPERFICIE)



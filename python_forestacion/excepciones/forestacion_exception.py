class ForestacionException(Exception):
    """Excepción base con prefijo estándar del sistema."""
    def __init__(self, mensaje: str = "Error en PythonForestal"):
        if "[PythonForestal]" not in mensaje:
            mensaje = f"[PythonForestal] {mensaje}"
        super().__init__(mensaje)

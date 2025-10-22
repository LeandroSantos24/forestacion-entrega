"""
Archivo integrador generado automaticamente
Directorio: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\Entidades\terrenos
Fecha: 2025-10-22 00:34:38
Total de archivos integrados: 4
"""

# ================================================================================
# ARCHIVO 1/4: __init__.py
# Ruta: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\Entidades\terrenos\__init__.py
# ================================================================================



# ================================================================================
# ARCHIVO 2/4: plantacion.py
# Ruta: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\Entidades\terrenos\plantacion.py
# ================================================================================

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


# ================================================================================
# ARCHIVO 3/4: registro_forestal.py
# Ruta: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\Entidades\terrenos\registro_forestal.py
# ================================================================================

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


# ================================================================================
# ARCHIVO 4/4: tierra.py
# Ruta: C:\Users\leand\OneDrive\Documentos\Diseño de sistemas\EntregaForestacion\python_forestacion\Entidades\terrenos\tierra.py
# ================================================================================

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



from python_forestacion.servicios.negocio.fincas_service import FincasService
def test_crear_listar_buscar_eliminar_finca():
    svc = FincasService()
    t = svc.crear_finca(1, 50.0, "Ruta 7", "Finca Demo")
    assert t.id_padron == 1 and t.plantacion is not None
    assert any(p.nombre == "Finca Demo" for p in svc.listar_plantaciones())
    assert svc.buscar_plantacion("Finca Demo") is not None
    assert svc.eliminar_finca("Finca Demo") is True
    assert svc.buscar_plantacion("Finca Demo") is None

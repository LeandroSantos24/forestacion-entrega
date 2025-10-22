class Observable:
    def __init__(self):
        self._observadores = []
    def agregar_observador(self, observador):
        if observador not in self._observadores:
            self._observadores.append(observador)
    def eliminar_observador(self, observador):
        if observador in self._observadores:
            self._observadores.remove(observador)
    def notificar(self, *args, **kwargs):
        for obs in list(self._observadores):
            obs.actualizar(self, *args, **kwargs)

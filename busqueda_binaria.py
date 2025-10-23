class BusquedaBinaria:
    def __init__(self, lista):
        self.lista = lista

    def buscar(self, objetivo):
        return self._buscar_(objetivo, 0, len(self.lista) - 1)

    def _buscar_(self, objetivo, izquierda, derecha):
        if izquierda > derecha:
            return False

        medio = (izquierda + derecha) // 2
        if self.lista[medio] == objetivo:
            return True
        elif self.lista[medio] < objetivo:
            return self._buscar_(objetivo, medio + 1, derecha)
        else:
            return self._buscar_(objetivo, izquierda, medio - 1)

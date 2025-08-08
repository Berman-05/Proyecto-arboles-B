class NodoB:
    def __init__(self, t, es_hoja=True):
        self.t = t
        self.es_hoja = es_hoja
        self.claves = []
        self.hijos = []

    def dividir(self, padre, indice):
        nuevo_nodo = NodoB(self.t, self.es_hoja)
        medio = self.t - 1


        nuevo_nodo.claves = self.claves[medio + 1:]
        self.claves = self.claves[:medio]

        if not self.es_hoja:
            nuevo_nodo.hijos = self.hijos[medio + 1:]
            self.hijos = self.hijos[:medio + 1]


        padre.claves.insert(indice, self.claves.pop())
        padre.hijos.insert(indice + 1, nuevo_nodo)


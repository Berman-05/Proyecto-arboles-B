from  nodo import NodoB
class ArbolB:
    def __init__(self, t):
        self.t = t
        self.raiz = NodoB(t)

    def insertar(self, proveedor):
        nodo = self.raiz
        if len(nodo.claves) == (2 * self.t) - 1:
            nuevo_raiz = NodoB(self.t, es_hoja=False)
            nuevo_raiz.hijos.append(self.raiz)
            nodo.dividir(nuevo_raiz, 0)
            self.raiz = nuevo_raiz
            self._insertar_no_lleno(self.raiz, proveedor)
        else:
            self._insertar_no_lleno(nodo, proveedor)

    def _insertar_no_lleno(self, nodo, proveedor):
        if nodo.es_hoja:
            nodo.claves.append(proveedor)
            nodo.claves.sort(key=lambda x: x.Id)
        else:
            i = len(nodo.claves) - 1
            while i >= 0 and proveedor.Id < nodo.claves[i].Id:
                i -= 1
            i += 1
            if len(nodo.hijos[i].claves) == (2 * self.t) - 1:
                nodo.hijos[i].dividir(nodo, i)
                if proveedor.Id > nodo.claves[i].Id:
                    i += 1
            self._insertar_no_lleno(nodo.hijos[i], proveedor)

    def buscar_por_servicio(self, servicio):
        return self._buscar_por_servicio(self.raiz, servicio)

    def _buscar_por_servicio(self, nodo, servicio):
        resultado = []
        for clave in nodo.claves:
            if clave.Servicio == servicio:
                resultado.append(clave)
        if not nodo.es_hoja:
            for hijo in nodo.hijos:
                resultado.extend(self._buscar_por_servicio(hijo, servicio))
        return resultado

    def recorrido_inorden(self, criterio="Nombre"):
        resultado = []
        self._recorrido_inorden(self.raiz, resultado, criterio)
        return resultado

    def _recorrido_inorden(self, nodo, resultado, criterio):
        if nodo.es_hoja:
            resultado.extend(sorted(nodo.claves, key=lambda x: getattr(x, criterio)))
        else:
            for i in range(len(nodo.claves)):
                self._recorrido_inorden(nodo.hijos[i], resultado, criterio)
                resultado.append(nodo.claves[i])
            self._recorrido_inorden(nodo.hijos[-1], resultado, criterio)
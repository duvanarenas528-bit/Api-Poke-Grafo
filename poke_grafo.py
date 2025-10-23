import requests

class PokeGrafo:
    def __init__(self, url):
        self.url = url
        self.grafo = {}
        self.obtener_datos()

    def obtener_datos(self):
        respuesta = requests.get(self.url)
        if respuesta.status_code == 200:
            datos = respuesta.json()
            chain = datos["chain"]
            self.grafo = self.construir_grafo(chain)
        else:
            print("Error al obtener los datos de la API.")
            self.grafo = {}

    def construir_grafo(self, chain):
        grafo = {}
        pokemon_actual = chain["species"]["name"]
        evoluciones = [evo["species"]["name"] for evo in chain["evolves_to"]]
        grafo[pokemon_actual] = evoluciones

        for evolucion in chain["evolves_to"]:
            sub_grafo = self.construir_grafo(evolucion)
            grafo.update(sub_grafo)
        return grafo

    def mostrar_grafo(self):
        print("📘 Grafo (Lista de Adyacencia):")
        for pokemon, evoluciones in self.grafo.items():
            print(f"{pokemon} → {evoluciones}")

    def obtener_lista_ordenada(self):
        return sorted(self.grafo.keys())

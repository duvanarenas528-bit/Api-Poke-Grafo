from poke_grafo import PokeGrafo
from busqueda_binaria import BusquedaBinaria

if __name__ == "__main__":
    url = "https://pokeapi.co/api/v2/evolution-chain/1/"
    pokegrafo = PokeGrafo(url)

    pokegrafo.mostrar_grafo()

    lista_pokemon = pokegrafo.obtener_lista_ordenada()
    print("\n📋 Lista ordenada de Pokémon:", lista_pokemon)

    buscador = BusquedaBinaria(lista_pokemon)

    objetivo_1 = "ivysaur"
    objetivo_2 = "charmander"

    print(f"\n¿'{objetivo_1}' está en la cadena? →", buscador.buscar(objetivo_1))
    print(f"¿'{objetivo_2}' está en la cadena? →", buscador.buscar(objetivo_2))

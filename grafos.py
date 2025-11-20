from collections import defaultdict

class Grafo:
    def __init__(self):
        self.grafo = defaultdict(list)

    def adicionar_aresta(self, u, v):
        # adiciona uma aresta direcionada de u para v
        self.grafo[u].append(v)

    # Busca em profundidade Padrão
    def dfs_util(self, v, visitados):
        
        visitados.add(v)
        print(v, end=' ')

        for vizinho in self.grafo[v]:
            if vizinho not in visitados:
                self.dfs_util(vizinho, visitados)

    def dfs(self, v):

        visitados = set()
        print(f"DFS iniciando em {v}: ", end="")
        self.dfs_util(v, visitados)
        print()

    # Detecção de ciclos
    def detectar_ciclo_util(self, v, visitados, pilha_recursao):
        visitados.add(v)
        pilha_recursao.add(v)

        for vizinho in self.grafo[v]:

            if vizinho not in visitados:
                if self.detectar_ciclo_util(vizinho, visitados, pilha_recursao):
                    return True

            elif vizinho in pilha_recursao:
                return True


        pilha_recursao.remove(v)
        return False

    def possui_ciclo(self):
        visitados = set()
        pilha_recursao = set()

        for node in list(self.grafo.keys()):
            if node not in visitados:
                if self.detectar_ciclo_util(node, visitados, pilha_recursao):
                    return True
        return False

if __name__ == "__main__":
    # Criação do grafo
    g = Grafo()
    
    # Exemplo: (0 -> 1 -> 2 -> 0)
    g.adicionar_aresta(0, 1)
    g.adicionar_aresta(0, 2)
    g.adicionar_aresta(1, 2)
    g.adicionar_aresta(2, 0)
    g.adicionar_aresta(2, 3)
    g.adicionar_aresta(3, 3)

    print("Atividade 1")
    g.dfs(2)

    print("\nAtividade 2")
    if g.possui_ciclo():
        print("O grafo contém ciclo.")
    else:
        print("O grafo NÃO contém ciclo.")
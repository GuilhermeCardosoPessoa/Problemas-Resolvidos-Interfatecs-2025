# RESOLUÇÃO LUCIO NUNES DE LIRA - TREINAMENTO INTERFATECS FATEC DIADEMA

def cria_conexao(origem, destino, grafo):
    if origem not in grafo:
        grafo[origem] = set()
    grafo[origem].add(destino)
 
    if destino not in grafo:
        grafo[destino] = set()
    grafo[destino].add(origem)
 
def cria_grafo(qtd_conexoes):
    grafo = dict() # lista de adjacências (implementada em dicionário)
 
    for _ in range(qtd_conexoes):
        v1, v2 = input().split()
        cria_conexao(v1, v2, grafo)
 
    return grafo
 
def exibe_conexoes(grafo):
    entrada = input()
    while entrada != '* *':
        p1, p2 = entrada.split()
        d = distancia(p1, p2, grafo)
        print(f'{p1}-{p2} = ', end='')
        if d != -1: print(d)
        else: print('sem conexao')
        entrada = input()
 
def distancia1(origem, destino, grafo, caminho):
    fila = [(origem, 0)] # enfileirando a origem
    while fila != []:
        vertice, distancia_origem = fila.pop(0) # desenfileira
        if vertice == destino:
            return distancia_origem
        elif destino in grafo[vertice]:
            return distancia_origem + 1
        else:
            caminho.add(vertice)
            for vizinho in grafo[vertice]:
                if vizinho not in caminho:
                    fila.append((vizinho, distancia_origem + 1))
    return -1
 
def distancia(origem, destino, grafo): # wrapper
    caminho = set()
    return distancia1(origem, destino, grafo, caminho)
def main():
    qtd_conexoes = int(input())
    conexoes = cria_grafo(qtd_conexoes)
    _ = input()
    exibe_conexoes(conexoes)
 
main()
from random import randint

labirinto = {
    1: [2, 4],
    2: [1, 3, 5],
    3: [2, 6],
    4: [1, 5, 7],
    5: [2, 4, 6, 8],
    6: [3, 5, 9],
    7: [4, 8],
    8: [5, 7, 9],
    9: [6, 8]
}

contador_posicao = {}

def calcula_proximo_passo(posicao, labirinto):
    proximo = labirinto[posicao][randint(0, len(labirinto[posicao]) - 1)]
    return proximo

def conta_proximo_passo(posicao, contador_posicao):
    if posicao in contador_posicao.keys():
        contador_posicao[posicao] += 1
    else:
        contador_posicao[posicao] = 1
    return contador_posicao

def conta_posicoes(posicao, contador_posicao, total):
    for i in range(total):
        posicao = calcula_proximo_passo(posicao, labirinto)
        contador_posicao = conta_proximo_passo(posicao, contador_posicao)
    return contador_posicao

def calcula_probabilidades(contador_posicao):
    return {k: f"{round((contador_posicao[k] / total) * 100, 2)}%" for k in sorted(contador_posicao)}

posicao = 5
contador_posicao[posicao] = 1
total = 10000

contador_posicao = calcula_probabilidades(
    conta_posicoes(
        posicao, 
        contador_posicao, 
        total
    )
)

print("Probabilidades: ")
for key in contador_posicao.keys():
    print(f"{key}: {contador_posicao[key]}")

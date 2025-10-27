#Gerador de tabuada

def tabuada(num):
    resultados = {}
    for i in range(1,11):
        resultados[i] = num * i
    return resultados
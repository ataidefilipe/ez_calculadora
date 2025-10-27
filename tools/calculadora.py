#CALCULADORA SIMPLES
def calculador(a, b, processo):
    '''Função que realiza operações matemáticas básicas.'''
    if processo == 'soma':
        return a + b
    if processo == 'subtracao':
        return a - b
    if processo == 'multiplicacao':
        return a * b
    if processo == 'divisao':
        return a / b
    return None
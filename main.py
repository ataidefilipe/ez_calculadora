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

# Exemplo de uso
if __name__ == "__main__":
    userinput1 = float(input("Digite o primeiro número: "))
    userinput2 = float(input("Digite o segundo número: "))
    operacao = input("Digite a operação (soma, subtracao, multiplicacao, divisao): ").lower()

    resultado = calculador(userinput1, userinput2, operacao)
    
    if resultado is not None:
        print(f"O resultado da {operacao} é: {resultado}")
    else:
        print("Operação inválida.")
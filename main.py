from tools.calculadora import calculador
from tools.conversor_temperatura import conversor_temperatura
from tools.verificador_impar_par import verificador_impar_par
from tools.tabuada import tabuada
import random


# Exemplo de uso
if __name__ == "__main__":
    categoria = input("Escolha a categoria (calculadora/temperatura/impar-par/tabuada, adivinha): ").lower()

    if categoria == "calculadora":
        userinput1 = float(input("Digite o primeiro número: "))
        userinput2 = float(input("Digite o segundo número: "))
        operacao = input("Digite a operação (soma, subtracao, multiplicacao, divisao): ").lower()

        resultado = calculador(userinput1, userinput2, operacao)

        if resultado is not None:
            print(f"O resultado da {operacao} é: {resultado}")
        else:
            print("Operação inválida.")
    
    elif categoria == "temperatura":
        celsius = float(input("Digite a temperatura em Celsius: "))
        fahrenheit = conversor_temperatura(celsius)
        print(f"A temperatura em Fahrenheit é: {fahrenheit}")

    elif categoria == "impar-par":
        numero = int(input("Digite um número: "))
        resultado = verificador_impar_par(numero)
        print(f"O número é {resultado}.")
    
    elif categoria == "tabuada":
        numero = int(input("Digite o número que voce quer calcular a tabuada: "))
        resultados = tabuada(numero)
        print(f"Tabuada de {numero}: ", resultados)
    
    elif categoria == "adivinha":
        random_number = random.randint(1, 100)
        tentativas = 0
        max_tentativas = 5
        acertou = False
        print("Vamos iniciar o jogo, tente adivinhar o número entre 1 e 100")

        for i in range(max_tentativas):
            tentativas += 1
            if tentativas >= max_tentativas:
                print(f"Suas tentativas acabaram! O número era {random_number}.")
                break
            palpite = int(input("Digite seu palpite: "))
            if palpite == random_number:
                acertou = True
                print(f"Parabéns! Você acertou o número {random_number} em {tentativas + 1} tentativas.")
                break
            elif palpite < random_number:
                print("Tente um número maior.")
            else:
                print("Tente um número menor.")
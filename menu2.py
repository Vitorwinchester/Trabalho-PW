# -*- coding: utf-8 -*-
import os
import math
import random


# funcao para calcular a raiz quadrada
def raiz_quadrada():
    numero = float(input("digite os numeros para calcular a raiz quadrada: "))
    if numero < 0:
        print("nao e posssivel calcular a raiz quadrada de numeros negativos")
    else:
         resultado = math.sqrt(numero)
         print(f"a raiz quadrada de {numero} e {resultado}")
    input("pressione qualquer tecla para continuar...")


# funcao para calcular potencia
def potencia():
    base = float(input("digite a base:"))
    exponte = float(input("digite o exponte"))
    resultado = math.pow(base, exponte)
    print(f"{base} elevado a {exponte} e igual a {resultado}")
    input("pressione qulquer tecla para continuar...")

# funcao para gerar numeros randomico
def numero_aleatorio():
    inicio = int(input("digite o valor inicial do intervalo:"))
    fim = int(input("digite o valor final do intervalo:"))
    if inicio > fim:
         print("o valor inicial deve ser menor ou igual ao valor final:")
    else:
        numero = random.randint(inicio, fim)
        print(f"numero aleatorio gerado entre{inicio} e {fim}: {numero}")
    input("pressione qualquer tecla para continuar...")


# programa principal com menu
def main():


    while True:
        os.system("cls")
        print("\n=== MENU DE OPERACAO ===")
        print("1 - Raiz Quadrada")
        print("2 - Potencia")
        print("3 - Numero Randomico")
        print("4 - Sair")

        opcao = input ("Escolha uma opcao:")

        if opcao == '1':
           raiz_quadrada()
        elif opcao == '2':  # elseif opcao == '2':
             potencia()
        elif opcao == '3':
            numero_aleatorio()
        elif opcao == '4':
            print("Saindo do programa... ate logo")
            break
        else:
            print("opcao invalida! Tente novament.")

# executa o programa
if __name__ == "__main__":
    main()

    
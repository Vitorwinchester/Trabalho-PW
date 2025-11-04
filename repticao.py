# -*- coding: utf-8 -*-

# Programa: Multiplica interativo
import os

while True:
    # solicitar doia numeros do usuario
    os.system("cls")
    num1 = float(input("Digite o primeiro numero:"))
    num2 = float(input("Digite o segundo numero:"))

    # Calcular a multiplicacao
    rs = num1 + num2


    # exibe o resultado
    print(f"\n O resultado da multiplicacao de {num1} x {num2} e = {rs}")

    # pergunta se o usuario deseja continuar
    continuar = input("Deseja fazer outro calculo? (s/n:)").strip().lower()

    # se o usuario digitar "n", o programa encerra
    if continuar != 's':
       print("\n Programa encerrado. ate logo!")
    break

print("-" * 40) # seprador visual
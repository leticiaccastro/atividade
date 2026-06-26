continuar = "s"

while continuar.lower() == "s":

    numero = int(input("Digite um número inteiro: "))

    print(f"\nTabuada do {numero}:\n")

    for i in range(1, 11):
        print(f"{numero} x {i} = {numero * i}")

    continuar = input("\nDeseja ver outra tabuada? (s/n): ")

print("\nObrigado por utilizar o programa. Até a próxima!")
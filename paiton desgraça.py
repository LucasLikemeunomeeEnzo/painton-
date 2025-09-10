# numerocli = int(input("Clientes voce querer?"))
# clientes = [["jose","edo","pe"],[35, 40,10], ["red","green", "blue"]]

# print(clientes[0][1])
# print(clientes[1][1])
# print(clientes[2][1])


# vetor = [0 for i in range(numerocli)]
# for i in range(numerocli):
#     clientes.insert(i, input("digite nome do cliente")) 
# print(clientes)
# clientes.pop(2)
# print(clientes)

# numerocli = int(input("Clientes voce querer?"))
# vetor = [0 for i in range(numerocli)]

# for i in range(numerocli):
#     print("\n digite os dados da pessoas {i}")
#     nome = input("Nome")
#     idade = input("Idade")
#     sexo = input("Sexo")

#     vetor[i] = {
#         "nome": nome,
#         "idade": idade,
#         "sexo": sexo
#     }

# print("\n Lista de pessoas cadastradas")
# for pessoas in vetor:
#     print(pessoas)


from random import randint

computador = randint(0,100)
print(computador)
Nadivinhou = True
while(Nadivinhou):
    digite = int(input("advinhou o(s) seguintes numeros: "))
    if(digite<computador):
        print("\nmaior que isso\n")
    elif(digite>computador):
        print("/nmenor que isso/n")
    else:
        print(f"\n Pabens\n")
        Nadivinhou = False

    




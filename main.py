import random

caracteres = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
tamanho = int(input("Digite o comprimento desejado para a senha: "))
senha = ""
for i in range(tamanho):
    senha += random.choice(caracteres)
print("Senha gerada:", senha)

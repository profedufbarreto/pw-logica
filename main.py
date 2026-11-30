import random

senha = random.randint(1, 20)
tentativas = 0

print("Pensei num número de 1 a 20. Tenta adivinhar!")

while True:
    palpite = int(input("\nSeu palpite: "))
    tentativas += 1

    if palpite == senha:
        print(f"Acertou em {tentativas} tentativas!")
        break
    elif palpite < senha:
        print("Muito baixo! Tenta um número maior.")
    else:
        print("Muito alto! Tenta um número menor.")

if tentativas <= 3:
    print("Excelente, você é muito bom!")
elif tentativas <= 6:
    print("Nada mal!")
else:
    print("Foi difícil hein!")
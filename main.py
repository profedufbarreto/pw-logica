idade = int(input("Qual a sua idade? "))
altura = float(input("Qual a sua altura (em metros)? "))

if idade < 4:
    print("Entrada gratuita! Mas precisa de acompanhante adulto.")
elif idade <= 12 and altura >= 1.20:
    print("Meia-entrada infantil. Pode ir em todos os brinquedos!")
elif idade <= 12 and altura < 1.20:
    print("Meia-entrada infantil. Apenas brinquedos para crianças pequenas.")
elif idade >= 13 and idade <= 64:
    print("Entrada inteira.")
else:
    print("Entrada gratuita para idosos (65+)!")
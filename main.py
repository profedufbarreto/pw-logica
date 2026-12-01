notas = {
    "Ana": 8.5,
    "Bruno": 6.0,
    "Carla": 9.2,
}

# acessar um valor pela chave
print(f"Nota da Ana: {notas['Ana']}")

# percorrer as chaves e os valores
for nome, nota in notas.items():
    print(f"{nome} tirou {nota}")
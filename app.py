boletim = {
    "Ana": [],
    "Bruno": [],
    "Carla": [],
    "David": []
}

print("--- Cadastro de Notas ---")
for aluno in boletim:
    print(f"Digite as 4 notas de {aluno}:")
    for i in range(1, 5):
        nota = float(input(f"Nota {i}: "))
        boletim[aluno].append(nota)
    print("-" * 20)

print("\n--- Sistema de Consulta de Notas ---")
while True:
    consulta = input("\nDigite o nome do aluno para ver o boletim (ou 'sair' para encerrar): ").capitalize()

    if consulta == 'Sair':
        break
    
    if consulta in boletim:
        notas = boletim[consulta]
        media = sum(notas) / len(notas)
        
        if media >= 7:
            situacao = "APROVADO"
        elif media >= 5:
            situacao = "RECUPERAÇÃO"
        else:
            situacao = "REPROVADO"
            
        print(f"\n--- Boletim de {consulta} ---")
        print(f"Notas: {notas}")
        print(f"Média: {media:.2f}")
        print(f"Situação: {situacao}")
        print("-" * 25)
    else:
        print("Aluno não encontrado. Tente novamente.")

print("Sistema encerrado.")

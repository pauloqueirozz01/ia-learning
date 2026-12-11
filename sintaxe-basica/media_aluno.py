header = """
<== PROGRAMA PARA CALCULAR MEDIA DE ALUNO ==>
"""
print(header);

nome_aluno = str(input("Digite o nome do aluno:\n"));
nome_disciplina = str(input("Digite o nome da disciplina:\n"))
media_disciplina = float(input("Qual a média da disciplina? (Ex: 7.0)\n"))

print(f"""
Nome do aluno:{nome_aluno}, 
Nome da disciplina: {nome_disciplina}
""")

print("Agora, digite as notas do aluno.")
nota1 = float(input("Digite a primeira nota."))
nota2 = float(input("Digite a segunda nota."))
nota3 = float(input("Digite a terceira nota."))
notas = nota1 + nota2 + nota3;

media_notas = notas / 3 

print(f"{nome_disciplina} tem média de {media_disciplina}.")
print(f"Verificando aprovação do aluno: {nome_aluno}")

if media_notas > media_disciplina:
  print(f"Média das notas: {media_notas}")
  print(f"O aluno: {nome_aluno}, está aprovado.")
elif media_notas > 5 and media_notas < media_disciplina:
  print(f"Média das notas: {media_notas}")
  print(f"O aluno: {nome_aluno}, está de recuperação.")
else :
  print(f"Média das notas: {media_notas}")
  print(f"O aluno: {nome_aluno}, está reprovado.")
import csv

# 1. Função dando boas-vindas
def boas_vindas():
    print('Olá, seja bem vindo!')

# 6. Programação Orientada a Objetos - Classe Aluno
class Aluno:
    def __init__(self, nome, idade, nota):
        self.nome = nome
        self.idade = idade
        self.nota = nota
    
    def exibir_informacoes(self):
        print(f"Nome: {self.nome}, Idade: {self.idade}, Nota: {self.nota}")

# 2. Dicionário para cadastro
def cadastro_alunos():
    lista_alunos = []
    while True:
        nome = input("Digite o nome do aluno (ou 'sair' para finalizar): ")
        if nome.lower() == 'sair':
            break
        
        try:
            idade = int(input(f"Digite a idade de {nome}: "))
            nota = float(input(f"Digite a nota de {nome}: "))
            
            # Adiciona à lista
            aluno = Aluno(nome, idade, nota)
            lista_alunos.append(aluno)
            print(f"Aluno {nome} cadastrado.")
        except ValueError:
            print("Entrada inválida. Por favor, digite um número para idade e nota.")
    
    return lista_alunos

# 3. Operações com os dados
def operar_dados(lista_alunos):
    if not lista_alunos:
        return

    # Calcular a média
    soma_notas = sum(aluno.nota for aluno in lista_alunos)
    media = soma_notas / len(lista_alunos)
    print(f"\nMédia das notas: {media:.2f}")

    # Alunos com nota acima de 7
    alunos_acima_7 = sum(1 for aluno in lista_alunos if aluno.nota > 7)
    print(f"{alunos_acima_7} alunos têm nota acima de 7.")

    # Nomes em ordem alfabética
    nomes_ordenados = sorted([aluno.nome for aluno in lista_alunos])
    print(f"Nomes em ordem alfabética: {', '.join(nomes_ordenados)}")

# 4. Laços de repetição e condicionais
def imprimir_status_alunos(lista_alunos):
    if not lista_alunos:
        return

    print("\n--- Status dos Alunos ---")
    for aluno in lista_alunos:
        status = ''
        if aluno.nota >= 7:
            status = 'Aprovado'
        elif 5 <= aluno.nota < 7:
            status = 'Recuperação'
        else:
            status = 'Reprovado'
        print(f"Nome: {aluno.nome} | Nota: {aluno.nota} | Situação: {status}")

# 5. Manipulação de arquivos
def salvar_dados_csv(lista_alunos, nome_arquivo="alunos.csv"):
    if not lista_alunos:
        print("Nenhum dado para salvar.")
        return
    
    with open(nome_arquivo, 'w', newline='', encoding='utf-8') as arquivo_csv:
        escritor = csv.writer(arquivo_csv)
        escritor.writerow(['Nome', 'Idade', 'Nota'])  # Cabeçalho
        for aluno in lista_alunos:
            escritor.writerow([aluno.nome, aluno.idade, aluno.nota])
    print(f"\nDados salvos com sucesso em {nome_arquivo}")

def ler_dados_csv(nome_arquivo="alunos.csv"):
    try:
        with open(nome_arquivo, 'r', encoding='utf-8') as arquivo_csv:
            leitor = csv.reader(arquivo_csv)
            next(leitor) 
            print(f"\n--- Conteúdo do Arquivo {nome_arquivo} ---")
            for linha in leitor:
                print(f"Nome: {linha[0]}, Idade: {linha[1]}, Nota: {linha[2]}")
    except FileNotFoundError:
        print(f"Erro: O arquivo '{nome_arquivo}' não foi encontrado.")


boas_vindas()

alunos_cadastrados = cadastro_alunos()

if alunos_cadastrados:
    operar_dados(alunos_cadastrados)
    imprimir_status_alunos(alunos_cadastrados)
    salvar_dados_csv(alunos_cadastrados)
    ler_dados_csv()
else:
    print("Nenhum aluno foi cadastrado para processamento.")
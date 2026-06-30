
#ETAPA 1
import csv

dados = [
    ["Ensaio_ID", "Forca_N", "Deslocamento_mm"],
    ["E-001", "2450.0", "1.2"],
    ["E-002", "3800.0", "1.8"],
    ["E-003", "4500.0", "2.1"],
    ["E-004", "1200.0", "0.6"],
    ["E-005", "5100.0", "3.0"]
]

with open("dados_ensaio.csv", "w", newline="", encoding="utf-8") as arquivo:
    escritor = csv.writer(arquivo)
    escritor.writerows(dados)

print("Arquivo dados_ensaio.csv criado com sucesso!")
import math

#ETAPA 2

with open("dados_ensaio.csv", "r", encoding="utf-8") as arquivo:
    cabecalho = arquivo.readline().strip().split(",")

print("Colunas detectadas:", cabecalho)

if "Forca_N" in cabecalho:
    print("Arquivo de ensaios compatível!")

#ETAPA 3

ids_vetor = []
forca_vetor = []
deslocamento_vetor = []

with open("dados_ensaio.csv", "r", encoding="utf-8") as arquivo:
    linhas = arquivo.readlines()

    for linha in linhas[1:]:
        partes = linha.strip().split(",")

        ids_vetor.append(partes[0])
        forca_vetor.append(float(partes[1]))
        deslocamento_vetor.append(float(partes[2]))

print("\nDados carregados com sucesso!")

#ETAPA 4
def calcular_tensao(forca_newton, diametro_mm):
    area = math.pi * (diametro_mm / 2) ** 2
    return forca_newton / area


def calcular_deformacao(deslocamento_mm, comprimento_inicial_mm):
    return deslocamento_mm / comprimento_inicial_mm

#ETAPA 5 

diametro = 8.0
comprimento_l0 = 50.0

tensoes_calculadas = []
deformacoes_calculadas = []

for i in range(len(forca_vetor)):
    tensao = calcular_tensao(forca_vetor[i], diametro)
    deformacao = calcular_deformacao(deslocamento_vetor[i], comprimento_l0)

    tensoes_calculadas.append(round(tensao, 2))
    deformacoes_calculadas.append(round(deformacao, 4))

print("\nResultados Calculados")

for i in range(len(ids_vetor)):
    print(
        ids_vetor[i],
        "-",
        tensoes_calculadas[i],
        "MPa",
        "-",
        deformacoes_calculadas[i]
    )

#ETAPA 6

categorias = []

for t in tensoes_calculadas:

    if t > 80:
        categorias.append("Classe A (Excelente)")

    elif t >= 40:
        categorias.append("Classe B (Intermediário)")

    else:
        categorias.append("Classe C (Frágil / Ajustar Lote)")

print("\nClassificação")

for i in range(len(ids_vetor)):
    print(
        ids_vetor[i],
        "->",
        categorias[i]
    )

#ETAPA 7

while True:

    opcao = input(
        "\nDigite o ID do ensaio (E-001...) ou SAIR: "
    ).upper()

    if opcao == "SAIR":
        break

    if opcao in ids_vetor:

        indice = ids_vetor.index(opcao)

        print("\n==============================")
        print("RELATÓRIO DO ENSAIO")
        print("==============================")
        print("ID:", ids_vetor[indice])
        print("Força:", forca_vetor[indice], "N")
        print("Deslocamento:", deslocamento_vetor[indice], "mm")
        print("Tensão:", tensoes_calculadas[indice], "MPa")
        print("Deformação:", deformacoes_calculadas[indice])
        print("Status:", categorias[indice])

    else:
        print("Ensaio não encontrado.")

#ETAPA 8

with open(
    "relatorio_ensaios_final.txt",
    "w",
    encoding="utf-8"
) as relatorio:

    relatorio.write("=========================================\n")
    relatorio.write("RELATÓRIO FINAL DOS ENSAIOS\n")
    relatorio.write("=========================================\n\n")

    for i in range(len(ids_vetor)):

        relatorio.write(
            f"ID: {ids_vetor[i]}\n"
            f"Força: {forca_vetor[i]} N\n"
            f"Deslocamento: {deslocamento_vetor[i]} mm\n"
            f"Tensão: {tensoes_calculadas[i]} MPa\n"
            f"Deformação: {deformacoes_calculadas[i]}\n"
            f"Status: {categorias[i]}\n"
            "-----------------------------------------\n"
        )

print("\nRelatório salvo em relatorio_ensaios_final.txt")

#ETAPA 9

try:

    with open("dados_ensaio.csv", "r", encoding="utf-8"):
        print("\nTeste de leitura realizado com sucesso.")

except FileNotFoundError:

    print("ERRO: dados_ensaio.csv não encontrado.")

except ValueError:

    print("ERRO: dados inválidos no arquivo CSV.")

print("\nPrograma encerrado com sucesso!")
import openpyxl
import os

folder = r"./analiticos_amil"

for filename in os.listdir(folder):
    name_filename = os.path.join(folder, filename)

    wb = openpyxl.load_workbook(name_filename)
    ws = wb.active

    nome_extraido = ws["A3"].value
    inicio_nome = nome_extraido.find("-")
    nome = nome_extraido[inicio_nome + 1:].strip()

    vencimento_extraido = ws["D3"].value
    inicio_vencimento = vencimento_extraido.find(":")
    vencimento_sem_formatar = vencimento_extraido[inicio_vencimento + 1:].strip()
    vencimento = vencimento_sem_formatar.replace("/", "_")

    novo_nome = f"./analiticos_amil/ANALITICO AMIL SAUDE - {nome} - VENCIMENTO {vencimento}.xlsx"

    os.rename(name_filename, novo_nome)
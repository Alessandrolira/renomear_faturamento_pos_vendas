import os
import pdfplumber
import re

folder = r".\boleto_GNDI"

for filename in os.listdir(folder):
    if filename.lower().endswith(".pdf"):
        name_file = os.path.join(folder, filename)

        with pdfplumber.open(name_file) as pdf:
            primeira_pagina = pdf.pages[0]
            conteudo = primeira_pagina.extract_text()

        print("Processando arquivo:")

        try:
            encontrar_site = conteudo.find("WWW.GNDI.COM.BR")
            trecho = conteudo[encontrar_site:]
            match = re.search(r"\n([A-Z\s]+?)(?=\s+\d)", trecho)
            nome = match.group(1).strip()

            achar_barra_cnpj = conteudo.find("/", encontrar_site + 1)
            inicio_codigo = conteudo.find(" ", achar_barra_cnpj)
            fim_codigo = conteudo.find("\n", inicio_codigo + 1)
            codigo = conteudo[inicio_codigo:fim_codigo].strip()

            novo_nome = f"./boleto_GNDI/BOLETO GNDI - {nome} - {codigo}.pdf"

            os.rename(name_file, novo_nome)

        except Exception as e:
            print("Erro ao processar:", e)
            input("Erro ao renomear CONTATE O TI, digite qualquer letra para continuar")

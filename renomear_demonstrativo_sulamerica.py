import os
import pdfplumber

folder = r".\demonstrativo_sulamerica"

for filename in os.listdir(folder):
    if filename.lower().endswith(".pdf"):
        name_file = os.path.join(folder, filename)

        with pdfplumber.open(name_file) as pdf:
            primeira_pagina = pdf.pages[0]
            conteudo = primeira_pagina.extract_text()

        print("Processando arquivo:")

        try:

            print(conteudo)

        except Exception as e:
            print("Erro ao processar:", e)
            input("Erro ao renomear CONTATE O TI, digite qualquer letra para continuar")

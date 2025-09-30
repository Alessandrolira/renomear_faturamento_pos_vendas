import os
import pdfplumber

folder = r".\demonstrativo_GNDI"

for filename in os.listdir(folder):
    if filename.lower().endswith(".pdf"):
        name_file = os.path.join(folder, filename)

        with pdfplumber.open(name_file) as pdf:
            primeira_pagina = pdf.pages[0]
            conteudo = primeira_pagina.extract_text()

        print("Processando arquivo:")

        try:

            encontrar_primeiro_contato = conteudo.find("Contrato")
            encontrar_segundo_contrato = conteudo.find("Contrato", encontrar_primeiro_contato + 1)
            inicio_razao_social = conteudo.find("-", encontrar_segundo_contrato + 1)
            fim_razao_social = conteudo.find("Período", inicio_razao_social + 1)
            razao_social = conteudo[inicio_razao_social + 1:fim_razao_social].strip()

            inicio_periodo = conteudo.find(":", fim_razao_social + 1)
            fim_periodo = conteudo.find("\n", inicio_periodo + 1)
            periodo_sem_formatar = conteudo[inicio_periodo + 1:fim_periodo].strip()
            periodo = periodo_sem_formatar.replace("/", "_")

            novo_nome = f"./demonstrativo_GNDI/DEMONSTRATIVO GNDI - {razao_social} - PERIODO {periodo}.pdf"

            os.rename(name_file, novo_nome)

            print("Concluído")

        except Exception as e:
            print("Erro ao processar:", e)
            input("Erro ao renomear CONTATE O TI, digite qualquer letra para continuar")

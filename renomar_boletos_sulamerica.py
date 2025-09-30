import os
import pdfplumber
import re

folder = r".\boleto_sulamerica"

for filename in os.listdir(folder):
    if filename.lower().endswith(".pdf"):
        name_file = os.path.join(folder, filename)

        with pdfplumber.open(name_file) as pdf:
            primeira_pagina = pdf.pages[0]
            conteudo = primeira_pagina.extract_text()

        print("Processando arquivo")

        try:
            encontrar_competencia = conteudo.find("Competencia:")
            inicio_competencia = conteudo.find(":", encontrar_competencia + 1)
            fim_competencia = conteudo.find("\n", inicio_competencia + 1)
            competencia_sem_formatar = conteudo[inicio_competencia + 1:fim_competencia].strip()
            competencia = competencia_sem_formatar.replace("/", "_")

            encontrar_compencacao = conteudo.find("COMPENSAÇÃO")
            inicio_vencimento = conteudo.find(".", encontrar_compencacao + 1)
            fim_vencimento = conteudo.find("\n", inicio_vencimento + 1)
            vencimento_sem_formatar = conteudo[inicio_vencimento + 1:fim_vencimento].strip()
            vencimento = vencimento_sem_formatar.replace("/", "_")

            encontrar_recibo_pagador = conteudo.find("RECIBO DO PAGADOR")
            trecho = conteudo[encontrar_recibo_pagador:]
            match = re.search(r"-\s*(.*?)(?=\d)", trecho)
            razao_social = match.group(1).strip()

            if conteudo.find("Prêmio Odonto") != -1:
                nome = " ODONTO "
            else:
                nome = ""

            if conteudo.find("Prêmio Saúde") != -1:
                saude = " SAUDE "
            else:
                saude = ""

            novo_nome = f"./boleto_sulamerica/BOLETO SULAMERICA{nome}{saude}- {razao_social} - COMP {competencia} - VENC {vencimento}.pdf"

            os.rename(name_file, novo_nome)

            print("Concluído")

        except:

            input("Erro ao renomear CONTATE O TI, digite qualquer letra para continuar")

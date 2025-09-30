import os
import pdfplumber

folder = r".\boleto_amil"

for filename in os.listdir(folder):
    if filename.lower().endswith(".pdf"):
        name_file = os.path.join(folder, filename)

        with pdfplumber.open(name_file) as pdf:
            primeira_pagina = pdf.pages[0]
            conteudo = primeira_pagina.extract_text()

        print("Processando arquivo:")

        try:
            encontrar_primeiro_pagador = conteudo.find("Pagador")
            inicio_razao_social = conteudo.find(" ", encontrar_primeiro_pagador + 1)
            fim_razao_social = conteudo.find("\n", inicio_razao_social + 1)
            razao_social = conteudo[inicio_razao_social:fim_razao_social].strip()

            encontrar_periodo = conteudo.find("PERÍODO DE")
            inicio_competencia = conteudo.find("/", encontrar_periodo + 1)
            fim_competencia = conteudo.find(" ", inicio_competencia + 1)
            competencia_sem_formatar = conteudo[inicio_competencia + 1:fim_competencia].strip()
            competencia = competencia_sem_formatar.replace("/", "_")

            encontrar_vencimento = conteudo.find("Vencto")
            inicio_vencimento = conteudo.find(":", encontrar_vencimento + 1)
            fim_vencimento = conteudo.find(" ", inicio_vencimento + 2)
            vencimento_sem_formatar = conteudo[inicio_vencimento + 1:fim_vencimento].strip()
            vencimento = vencimento_sem_formatar.replace("/", "_")

            novo_nome = f"./boleto_amil/Boleto - Amil - {razao_social} - COMP {competencia} - VENC {vencimento}.pdf"

            os.rename(name_file, novo_nome)

            print("concluído")

        except Exception as e:
            print("Erro ao processar:", e)
            input("Erro ao renomear CONTATE O TI, digite qualquer letra para continuar")

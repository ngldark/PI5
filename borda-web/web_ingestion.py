import os
import urllib.request
import boto3
from datetime import datetime

# ⚠️ ALTERE AQUI: Coloque o nome EXATO do seu bucket S3 da AWS
BUCKET_NAME = "p5-univesp"  
LOCAL_DIR = "./dados_web/"

# Dicionário mapeando os perfis aos links oficiais HTTPS fornecidos por você
URLS_DATASETS = {
    "e-saude_enfermagem": [
        "https://mid-dadosabertos.curitiba.pr.gov.br/sespaenfermagem/2026-05-06_Sistema_E-Saude_Enfermagem_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/sespaenfermagem/2026-04-06_Sistema_E-Saude_Enfermagem_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/sespaenfermagem/2026-03-06_Sistema_E-Saude_Enfermagem_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/sespaenfermagem/2026-02-06_Sistema_E-Saude_Enfermagem_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/sespaenfermagem/2026-01-06_Sistema_E-Saude_Enfermagem_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/sespaenfermagem/2025-12-06_Sistema_E-Saude_Enfermagem_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/sespaenfermagem/2025-11-06_Sistema_E-Saude_Enfermagem_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/sespaenfermagem/2025-02-26_Sistema_Saude_Ja_Agendas_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/sespaenfermagem/2025-10-06_Sistema_E-Saude_Enfermagem_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/sespaenfermagem/2025-09-06_Sistema_E-Saude_Enfermagem_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/sespaenfermagem/2025-08-06_Sistema_E-Saude_Enfermagem_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/sespaenfermagem/2025-07-06_Sistema_E-Saude_Enfermagem_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/sespaenfermagem/2025-06-06_Sistema_E-Saude_Enfermagem_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/sespaenfermagem/2025-05-06_Sistema_E-Saude_Enfermagem_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/sespaenfermagem/2025-04-06_Sistema_E-Saude_Enfermagem_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/sespaenfermagem/2025-03-06_Sistema_E-Saude_Enfermagem_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/sespaenfermagem/2025-02-27_Sistema_E-Saude_Enfermagem_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/sespaenfermagem/2025-02-26_Sistema_E-Saude_Enfermagem_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/sespaenfermagem/2025-02-06_Sistema_E-Saude_Enfermagem_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/sespaenfermagem/2025-01-06_Sistema_E-Saude_Enfermagem_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/sespaenfermagem/2024-12-16_Sistema_E-Saude_Enfermagem_-_Base_de_Dados.csv"
    ],
    "e-saude_medica": [
        "https://mid-dadosabertos.curitiba.pr.gov.br/SESPAMedicoUnidadesMunicipaisDeSaude/2026-05-06_Sistema_E-Saude_Medicos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SESPAMedicoUnidadesMunicipaisDeSaude/2026-04-06_Sistema_E-Saude_Medicos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SESPAMedicoUnidadesMunicipaisDeSaude/2026-03-06_Sistema_E-Saude_Medicos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SESPAMedicoUnidadesMunicipaisDeSaude/2026-02-06_Sistema_E-Saude_Medicos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SESPAMedicoUnidadesMunicipaisDeSaude/2026-01-06_Sistema_E-Saude_Medicos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SESPAMedicoUnidadesMunicipaisDeSaude/2025-12-06_Sistema_E-Saude_Medicos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SESPAMedicoUnidadesMunicipaisDeSaude/2025-11-06_Sistema_E-Saude_Medicos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SESPAMedicoUnidadesMunicipaisDeSaude/2025-10-06_Sistema_E-Saude_Medicos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SESPAMedicoUnidadesMunicipaisDeSaude/2025-09-06_Sistema_E-Saude_Medicos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SESPAMedicoUnidadesMunicipaisDeSaude/2025-08-06_Sistema_E-Saude_Medicos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SESPAMedicoUnidadesMunicipaisDeSaude/2025-07-06_Sistema_E-Saude_Medicos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SESPAMedicoUnidadesMunicipaisDeSaude/2025-06-06_Sistema_E-Saude_Medicos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SESPAMedicoUnidadesMunicipaisDeSaude/2025-05-06_Sistema_E-Saude_Medicos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SESPAMedicoUnidadesMunicipaisDeSaude/2025-04-06_Sistema_E-Saude_Medicos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SESPAMedicoUnidadesMunicipaisDeSaude/2025-03-06_Sistema_E-Saude_Medicos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SESPAMedicoUnidadesMunicipaisDeSaude/2025-02-27_Sistema_E-Saude_Medicos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SESPAMedicoUnidadesMunicipaisDeSaude/2025-02-26_Sistema_E-Saude_Medicos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SESPAMedicoUnidadesMunicipaisDeSaude/2025-02-06_Sistema_E-Saude_Medicos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SESPAMedicoUnidadesMunicipaisDeSaude/2025-01-06_Sistema_E-Saude_Medicos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SESPAMedicoUnidadesMunicipaisDeSaude/2024-12-16_Sistema_E-Saude_Medicos_-_Base_de_Dados.csv"
    ],
    "e-saude_odontologico": [
        "https://mid-dadosabertos.curitiba.pr.gov.br/sespaodontologico/2026-05-06_Sistema_E-Saude_Odontologico_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/sespaodontologico/2026-04-06_Sistema_E-Saude_Odontologico_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/sespaodontologico/2026-03-06_Sistema_E-Saude_Odontologico_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/sespaodontologico/2026-02-06_Sistema_E-Saude_Odontologico_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/sespaodontologico/2026-01-06_Sistema_E-Saude_Odontologico_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/sespaodontologico/2025-12-06_Sistema_E-Saude_Odontologico_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/sespaodontologico/2025-11-06_Sistema_E-Saude_Odontologico_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/sespaodontologico/2025-10-06_Sistema_E-Saude_Odontologico_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/sespaodontologico/2025-09-06_Sistema_E-Saude_Odontologico_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/sespaodontologico/2025-08-06_Sistema_E-Saude_Odontologico_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/sespaodontologico/2025-07-06_Sistema_E-Saude_Odontologico_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/sespaodontologico/2025-06-06_Sistema_E-Saude_Odontologico_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/sespaodontologico/2025-05-06_Sistema_E-Saude_Odontologico_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/sespaodontologico/2025-04-06_Sistema_E-Saude_Odontologico_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/sespaodontologico/2025-03-06_Sistema_E-Saude_Odontologico_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/sespaodontologico/2025-02-27_Sistema_E-Saude_Odontologico_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/sespaodontologico/2025-02-26_Sistema_E-Saude_Odontologico_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/sespaodontologico/2025-02-06_Sistema_E-Saude_Odontologico_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/sespaodontologico/2025-01-06_Sistema_E-Saude_Odontologico_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/sespaodontologico/2024-12-16_Sistema_E-Saude_Odontologico_-_Base_de_Dados.csv"
    ],
    "saude_ja": [
        "https://mid-dadosabertos.curitiba.pr.gov.br/SaudeJa/2026-05-06_Sistema_Saude_Ja_Acessos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SaudeJa/2026-05-06_Sistema_Saude_Ja_Agendamentos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SaudeJa/2026-05-06_Sistema_Saude_Ja_Agendas_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SaudeJa/2026-04-06_Sistema_Saude_Ja_Acessos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SaudeJa/2026-04-06_Sistema_Saude_Ja_Agendamentos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SaudeJa/2026-04-06_Sistema_Saude_Ja_Agendas_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SaudeJa/2026-03-06_Sistema_Saude_Ja_Acessos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SaudeJa/2026-03-06_Sistema_Saude_Ja_Agendamentos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SaudeJa/2026-03-06_Sistema_Saude_Ja_Agendas_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SaudeJa/2026-02-06_Sistema_Saude_Ja_Acessos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SaudeJa/2026-02-06_Sistema_Saude_Ja_Agendamentos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SaudeJa/2026-02-06_Sistema_Saude_Ja_Agendas_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SaudeJa/2026-01-06_Sistema_Saude_Ja_Acessos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SaudeJa/2026-01-06_Sistema_Saude_Ja_Agendamentos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SaudeJa/2026-01-06_Sistema_Saude_Ja_Agendas_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SaudeJa/2025-12-06_Sistema_Saude_Ja_Acessos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SaudeJa/2025-12-06_Sistema_Saude_Ja_Agendamentos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SaudeJa/2025-12-06_Sistema_Saude_Ja_Agendas_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SaudeJa/2025-11-06_Sistema_Saude_Ja_Acessos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SaudeJa/2025-11-06_Sistema_Saude_Ja_Agendamentos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SaudeJa/2025-11-06_Sistema_Saude_Ja_Agendas_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SaudeJa/2025-10-06_Sistema_Saude_Ja_Acessos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SaudeJa/2025-10-06_Sistema_Saude_Ja_Agendamentos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SaudeJa/2025-10-06_Sistema_Saude_Ja_Agendas_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SaudeJa/2025-09-06_Sistema_Saude_Ja_Acessos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SaudeJa/2025-09-06_Sistema_Saude_Ja_Agendamentos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SaudeJa/2025-09-06_Sistema_Saude_Ja_Agendas_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SaudeJa/2025-08-06_Sistema_Saude_Ja_Acessos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SaudeJa/2025-08-06_Sistema_Saude_Ja_Agendamentos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SaudeJa/2025-08-06_Sistema_Saude_Ja_Agendas_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SaudeJa/2025-07-06_Sistema_Saude_Ja_Acessos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SaudeJa/2025-07-06_Sistema_Saude_Ja_Agendamentos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SaudeJa/2025-07-06_Sistema_Saude_Ja_Agendas_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SaudeJa/2025-06-06_Sistema_Saude_Ja_Acessos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SaudeJa/2025-06-06_Sistema_Saude_Ja_Agendamentos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SaudeJa/2025-06-06_Sistema_Saude_Ja_Agendas_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SaudeJa/2025-05-06_Sistema_Saude_Ja_Acessos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SaudeJa/2025-05-06_Sistema_Saude_Ja_Agendamentos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SaudeJa/2025-05-06_Sistema_Saude_Ja_Agendas_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SaudeJa/2025-04-06_Sistema_Saude_Ja_Acessos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SaudeJa/2025-04-06_Sistema_Saude_Ja_Agendamentos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SaudeJa/2025-04-06_Sistema_Saude_Ja_Agendas_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SaudeJa/2025-03-06_Sistema_Saude_Ja_Acessos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SaudeJa/2025-03-06_Sistema_Saude_Ja_Agendamentos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SaudeJa/2025-03-06_Sistema_Saude_Ja_Agendas_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SaudeJa/2025-02-27_Sistema_Saude_Ja_Acessos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SaudeJa/2025-02-27_Sistema_Saude_Ja_Agendamentos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SaudeJa/2025-02-27_Sistema_Saude_Ja_Agendas_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SaudeJa/2025-02-26_Sistema_Saude_Ja_Acessos_-_Base_de_Dados.csv",
        "https://mid-dadosabertos.curitiba.pr.gov.br/SaudeJa/2025-02-26_Sistema_Saude_Ja_Agendamentos_-_Base_de_Dados.csv"
    ]
}

s3_client = boto3.client("s3")

def baixar_e_transmitir_s3():
    print(f"[{datetime.now()}] 🚀 Iniciando Motor Paralelo de Ingestão Web HTTPS...")
    
    for perfil, urls in URLS_DATASETS.items():
        print(f"\n📁 Processando perfil: {perfil}")
        caminho_pasta = os.path.join(LOCAL_DIR, perfil)
        os.makedirs(caminho_pasta, exist_ok=True)
        
        for url in urls:
            # Extrai o nome do arquivo a partir da URL
            nome_arquivo = url.split("/")[-1]
            caminho_local_arquivo = os.path.join(caminho_pasta, nome_arquivo)
            s3_key = f"bronze/{perfil}/{nome_arquivo}"
            
            print(f"   🌐 Baixando: {nome_arquivo} ...", end="", flush=True)
            try:
                # Faz o download físico do arquivo CSV real para o espaço do container
                urllib.request.urlretrieve(url, caminho_local_arquivo)
                print(" [DOWNLOAD OK]", end="", flush=True)
                
                # Faz o streaming direto para o Data Lake S3 (Camada Raw/Bronze)
                s3_client.upload_file(caminho_local_arquivo, BUCKET_NAME, s3_key)
                print(" -> [S3 UPLOAD CONCLUÍDO]", flush=True)
                
                # Remove o arquivo temporário local para preservar espaço em disco do container
                os.remove(caminho_local_arquivo)
                
            except Exception as e:
                print(f" [FALHA]: {str(e)}", flush=True)

if __name__ == "__main__":
    import time
    inicio = time.time()
    baixar_e_transmitir_s3()
    print(f"\n🎉 Pipeline HTTPS concluído com sucesso em {time.time() - inicio:.2f} segundos!")
import os
import subprocess
import boto3
from datetime import datetime

# ⚠️ ALTERE AQUI: Coloque o nome EXATO do seu bucket S3 da AWS
BUCKET_NAME = "p5-univesp"  
LOCAL_DIR = "./dados_origem/"

# Endpoints reais do módulo 'dadosabertos' da UFPR
ENDPOINTS_RSYNC = {
    "saude_ja": "rsync://dadosabertos.c3sl.ufpr.br/dadosabertos/curitiba/SaudeJa/",
    "e-saude_medica": "rsync://dadosabertos.c3sl.ufpr.br/dadosabertos/curitiba/SESPAMedicoUnidadesMunicipaisDeSaude/",
    "e-saude_enfermagem": "rsync://dadosabertos.c3sl.ufpr.br/dadosabertos/curitiba/SESPAEnfermagem/",
    "e-saude_odontologico": "rsync://dadosabertos.c3sl.ufpr.br/dadosabertos/curitiba/SESPAOdontologico/"
}

s3_client = boto3.client("s3")

def rodar_rsync_real(perfil, endpoint):
    print(f"\n[{datetime.now()}] 🔄 Sincronizando: {perfil} (Apenas dados de 2024) 🚀", flush=True)
    caminho_pasta = os.path.join(LOCAL_DIR, perfil)
    os.makedirs(caminho_pasta, exist_ok=True)
    
    # NOVAS FLAGS DE FILTRO:
    # 1. --include=*/ permite que o rsync navegue pelas pastas
    # 2. --include=*2026* garante a captura de arquivos deste ano
    # 3. --exclude=* descarta todo o passado (2022, 2023, 2024...)
    comando = [
        "rsync", "-av", 
        "--include=*/", 
        "--include=*2024*", 
        "--exclude=*", 
        endpoint, caminho_pasta
    ]
    
    processo = subprocess.Popen(comando, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    
    for linha in processo.stdout:
        print(f"   [{perfil}]: {linha.strip()}", flush=True)
        
    processo.wait()
    if processo.returncode == 0:
        print(f"✨ [OK] Sincronização de 2026 concluída para: {perfil}", flush=True)
    else:
        print(f"❌ [ERRO] Falha na sincronização de {perfil}", flush=True)

def upload_para_bronze_s3():
    """Varre a estrutura local da borda e faz o streaming direto para o Data Lake S3 (Camada Raw)"""
    print(f"\n[{datetime.now()}] 🚀 Iniciando upload dos arquivos reais para o Amazon S3...", flush=True)
    arquivos_enviados = 0
    
    for perfil in ENDPOINTS_RSYNC.keys():
        perfil_path = os.path.join(LOCAL_DIR, perfil)
        
        for root, dirs, files in os.walk(perfil_path):
            for file in files:
                caminho_local = os.path.join(root, file)
                s3_key = f"bronze/{perfil}/{file}"
                
                print(f"   -> Enviando: {s3_key} ...", end="", flush=True)
                s3_client.upload_file(caminho_local, BUCKET_NAME, s3_key)
                print(" [CONCLUÍDO]", flush=True)
                arquivos_enviados += 1
                
    print(f"\n🎉 Carga finalizada! Total de {arquivos_enviados} arquivos reais armazenados na Camada Bronze.")

if __name__ == "__main__":
    # Executa a captura de borda para cada um dos endpoints
    for perfil, endpoint in ENDPOINTS_RSYNC.items():
        rodar_rsync_real(perfil, endpoint)
        
    # Sobe os dados coletados de forma estruturada para a AWS
    upload_para_bronze_s3()
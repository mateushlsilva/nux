import requests
from bs4 import BeautifulSoup
from huggingface_hub import hf_hub_download
import os


class Web():
    def __init__(self):
        pass

    def requestSite(self, url):
        res = requests.get(url)
        soup = BeautifulSoup(res.text, "html.parser")
        return soup.get_text()
    
  
    def download_model(self, model_name="microsoft/Phi-3-mini-128k-instruct", filename="Phi-3-mini-128k-instruct.Q4_K_S.gguf"):
        try:
            # Verifica se já existe localmente
            if os.path.exists(filename):
                print(f"✅ Modelo já existe: {filename}")
                return filename

            print(f"⬇️  Baixando modelo {model_name} ...")
            model_path = hf_hub_download(
                repo_id=model_name,
                filename=filename,
                local_dir="./models"
            )
            print(f"✅ Modelo salvo em {model_path}")
            return model_path
        except Exception as e:
            print(f"❌ Erro ao baixar o modelo: {e}")
            return None



web = Web()
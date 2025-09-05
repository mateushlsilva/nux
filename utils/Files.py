from PyPDF2 import PdfReader

class Files():
    def __init__(self):
        pass

    def readTxt(self, file):
        with open(file, "r", encoding="utf-8") as f:
            content = f.read()
        return content
    
    def readPdf(self, file):
        reader = PdfReader(file)
        content = ""
        for page in reader.pages:
            content += page.extract_text() + "\n"
        return content
    
    def read(self, file):
        programming_extensions = (
            ".txt", ".py", ".js", ".ts", ".java", ".c", ".cpp", ".cs",
            ".go", ".rb", ".php", ".rs", ".swift", ".kt", ".m", ".sh", ".csv"
        )
        try:
            if file.endswith(programming_extensions):
                return self.readTxt(file)
            elif file.endswith(".pdf"):
                return self.readPdf(file)
            else:
                return f"Erro: formato de arquivo '{file.split('.')[-1]}' não suportado."
        except Exception as e:
            return f"Erro ao ler o arquivo: {e}"

files = Files()
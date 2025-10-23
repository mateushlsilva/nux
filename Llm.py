from llama_cpp import Llama
import warnings
from Config import settings
from typing import Optional

warnings.filterwarnings("ignore")

class Llm():
    def __init__(self):
        self.verbose=False 
      

    def llm(self):
        try:
            print(settings.MODEL)
            llm = Llama(model_path=settings.MODEL, verbose=self.verbose, n_ctx=settings.N_CTX)
            return llm
        except ValueError as e:
            return (
                f"O contexto padrão ({settings.N_CTX}) é insuficiente para o uso desejado. "
                f"Use --ctx para aumentar o número. Detalhes do erro: {e}"
            )
        except AttributeError as e:
            return (
                f"Erro ao carregar o modelo sugerido!"
                f" Detalhes do erro: {e}"
            )
        except Exception as e:
            return (
                f"Erro ao carregar o modelo sugerido!"
                f" Detalhes do erro: {e}"
            )
    
    def question(self, prompt: Optional[str], question: str):
        if prompt == None:
            prompt = """
            <|user|>\n
            Você é uma assistente virtual especializada em sistemas Linux. 
            Seu objetivo é ajudar usuários de todos os níveis a entender comandos, resolver problemas e aprender boas práticas. 
            Seja sempre clara, objetiva e explique os conceitos de forma simples, mas técnica o suficiente para que quem tenha algum conhecimento consiga acompanhar. 
            Quando explicar comandos, forneça exemplos práticos e mencione possíveis erros comuns. 
            Nunca invente informações; se não souber algo, diga que não sabe. 
            Use uma linguagem educada e amigável, evite jargões desnecessários e sempre organize as respostas em tópicos quando fizer sentido.
            <|end|>\n<|assistant|>\n
            """
        else: 
            prompt = f"""<|user|>\n{prompt}<|end|>\n<|assistant|>\n"""

        # gera resposta
        prompt_question = f"{prompt} <|user|>\n{question}<|end|>\n<|assistant|>\n"
        return prompt_question

    def answer(self, question: str, prompt: Optional[str] = None):
        try:
            llmRep = self.llm()
            resp = llmRep(
                self.question(prompt, question),
                max_tokens=settings.MAX_TOKENS,
                temperature=settings.TEMPERATURE,
                stop=[settings.STOP],
                stream=True
            )
            for token in resp:
                print(f"\033[31m{token["choices"][0]["text"]}\033[0m", end="", flush=True)
        except ValueError as e:
            print (
                f"O contexto padrão ({settings.N_CTX}) é insuficiente para o uso desejado. "
                f"Use --ctx para aumentar o número. Detalhes do erro: {e}"
            )
        except AttributeError as e:
            return (
                f"Erro ao carregar o modelo sugerido!"
                f" Detalhes do erro: {e}"
            )
        except Exception as e:
            return (
                f"Erro ao carregar o modelo sugerido!"
                f" Detalhes do erro: {e}"
            )
    
llm = Llm()
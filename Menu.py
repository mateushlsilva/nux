import argparse
from Llm import llm
from Config import settings
from utils.Files import files
from utils.Web import web

class Menu():
    def __init__(self):
        pass

    def get_args(self):
        parser = argparse.ArgumentParser(
            description="""Nux - sua assistente Linux em linha de comando.
            
            Exemplos de uso:
            nux -q "Como usar o comando ls?"
            """,
            formatter_class=argparse.RawDescriptionHelpFormatter
        )

        # Entrada de pergunta
        parser.add_argument(
            "-q", "--question",
            type=str,
            help="Pergunta para a Nux responder."
        )
        parser.add_argument(
            "-p", "--prompt",
            type=str,
            help="Prompt de sistema que define a personalidade e estilo da Nux. \
            Exemplo: um texto instruindo a assistente a ser especialista em Linux, \
            explicar comandos com exemplos e evitar jargões."
        )
        parser.add_argument(
            "-f", "--file",
            type=str,
            help="Arquivo contendo a pergunta/prompt."
        )

        parser.add_argument(
            "-u", "--url",
            type=str,
            help="Url do site."
        )

        # Controle de resposta
        parser.add_argument(
            "-m", "--max",
            type=int,
            default=500,
            help="Número máximo de tokens da resposta (default: 500)."
        )
        parser.add_argument(
            "-t", "--temperature",
            type=float,
            default=0.7,
            help="Temperatura da resposta (criatividade). (default: 0.7)"
        )
        parser.add_argument(
            "-s", "--stop",
            type=str,
            default="<|endoftext|>",
            help="Sequência de parada da resposta."
        )

        # Configuração e debug
        parser.add_argument(
            "--model",
            type=str,
            default="./models/Phi-3-mini-128k-instruct.Q4_K_S.gguf",
            help="Caminho do modelo a ser carregado."
        )
        parser.add_argument(
            "-d", "--download",
            type=str,
            help="Nome do modelo a ser abaixado."
        )
        parser.add_argument(
            "--ctx",
            type=int,
            default=512,
            help="Tamanho do contexto (default: 512)."
        )
        parser.add_argument(
            "-v", "--version",
            action="store_true",
            help="Mostra a versão do Nux."
        )

        return parser.parse_args()

    def menu(self):
        args = self.get_args()
        

        if args.version:
            print("Nux v1.0.0")
            exit(0)

        if args.max: settings.MAX_TOKENS = args.max
        if args.temperature: settings.TEMPERATURE = args.temperature
        if args.stop: settings.STOP = args.stop
        if args.model: settings.MODEL = args.model
        if args.ctx: settings.N_CTX = args.ctx

        if args.download:
            modelo = web.download_model(args.download, args.model)
            settings.MODEL = modelo
        
        if args.url:
            url = web.requestSite(args.url)
            args.question += f"Esse é o conteudo do site {url}"

        if args.prompt:
            if not args.question:
                print("O argumento --prompt depende de --question .")
                exit(1)
            if args.file:
                file = files.read(args.file)
                args.question = f"{args.question} esse é o arquivo {file}"
            llm.answer(question=args.question, prompt=args.prompt)
        elif args.question:
            if args.file:
                file = files.read(args.file)
                args.question = f"{args.question} esse é o arquivo {file}"
            llm.answer(question=args.question)
      


menu = Menu()
"""
main.py — Ponto de entrada da aplicação.

Responsável por:
  1. Carregar as variáveis de ambiente do arquivo .env (onde está a API key).
  2. Importar o pacote de ferramentas (o que as registra no agente).
  3. Criar o agente e rodar um loop de conversa no terminal.

Execute com:  python main.py
Saia digitando: sair, exit ou quit (ou Ctrl+C).
"""

from dotenv import load_dotenv

# Importar o pacote 'ferramentas' aciona os decoradores @registrar e popula a
# lista de ferramentas disponíveis. (O 'noqa' diz ao linter que o import é de propósito.)
import ferramentas  # noqa: F401
from agente import criar_agente_do_ambiente


def main():
    # Lê o arquivo .env e joga as variáveis para o ambiente do processo.
    load_dotenv()

    # Cria o agente (falha com mensagem clara se a chave não estiver no .env).
    try:
        agente = criar_agente_do_ambiente()
    except RuntimeError as erro:
        print(f"\n[ERRO] {erro}\n")
        return

    print("=" * 60)
    print("  Agente de IA com Tool Use (Google Gemini)")
    print("  Pergunte algo. Digite 'sair' para encerrar.")
    print("=" * 60)

    while True:
        try:
            pergunta = input("\nVocê: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nAté mais!")
            break

        if not pergunta:
            continue
        if pergunta.lower() in {"sair", "exit", "quit"}:
            print("Até mais!")
            break

        # O agente decide sozinho se usa alguma ferramenta ou responde direto.
        resposta = agente.responder(pergunta)
        print(f"\nAgente: {resposta}")


if __name__ == "__main__":
    main()

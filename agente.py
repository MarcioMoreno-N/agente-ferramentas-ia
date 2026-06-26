"""
agente.py — O "cérebro" do agente.

Aqui mora a lógica do AGENTE com TOOL USE. O fluxo é um laço (loop) de raciocínio:

    1. Enviamos a pergunta do usuário + a lista de ferramentas disponíveis ao Gemini.
    2. O modelo DECIDE sozinho:
         - responder diretamente em texto, OU
         - pedir para chamar uma ou mais ferramentas (function call).
    3. Se ele pediu uma ferramenta, NÓS a executamos em Python e devolvemos o
       resultado para o modelo.
    4. Com o resultado em mãos, o modelo pode responder ou pedir outra ferramenta.
    5. Repetimos até ele produzir uma resposta final em texto.

Esse ciclo "pensar -> agir -> observar -> pensar" é exatamente a base de qualquer
sistema de agentes (e, mais adiante, de sistemas multiagentes).
"""

import os

from google import genai
from google.genai import types

from ferramentas.registro import listar_declaracoes, executar

# Número máximo de rodadas de ferramentas numa mesma pergunta.
# Protege contra loops infinitos caso o modelo fique "preso" pedindo ferramentas.
MAX_RODADAS = 5


class Agente:
    """Encapsula a conexão com o Gemini e o loop de uso de ferramentas."""

    def __init__(self, api_key: str, modelo: str = "gemini-2.5-flash"):
        # Cria o cliente oficial do Gemini com a chave lida do .env.
        self.cliente = genai.Client(api_key=api_key)
        self.modelo = modelo

        # Monta a configuração que será enviada em toda chamada:
        #   - tools: as declarações das nossas ferramentas (o "cardápio" do modelo)
        #   - system_instruction: orienta o comportamento geral do agente
        self.config = types.GenerateContentConfig(
            tools=[types.Tool(function_declarations=listar_declaracoes())],
            system_instruction=(
                "Você é um assistente prestativo que responde em português do Brasil. "
                "Você tem ferramentas à disposição. Use-as sempre que forem úteis para "
                "responder com precisão (contas, data/hora, análise de texto). "
                "Se a pergunta não precisar de ferramenta, responda diretamente."
            ),
        )

    def responder(self, pergunta: str, verboso: bool = True) -> str:
        """
        Processa uma pergunta do usuário e devolve a resposta final em texto.

        Se `verboso` for True, imprime no terminal quando uma ferramenta é usada
        (ótimo para fins didáticos: você VÊ o agente raciocinando e agindo).
        """
        # `contents` é o histórico da conversa que cresce a cada passo do loop.
        contents = [
            types.Content(role="user", parts=[types.Part(text=pergunta)])
        ]

        for _ in range(MAX_RODADAS):
            resposta = self.cliente.models.generate_content(
                model=self.modelo,
                contents=contents,
                config=self.config,
            )

            candidato = resposta.candidates[0]
            partes = candidato.content.parts or []

            # Coletamos os pedidos de ferramenta (se houver) feitos pelo modelo.
            chamadas = [p.function_call for p in partes if p.function_call]

            # Sem pedido de ferramenta => o modelo já tem a resposta final.
            if not chamadas:
                return resposta.text

            # Guardamos no histórico o turno do modelo (que contém os function_call).
            contents.append(candidato.content)

            # Executamos CADA ferramenta pedida e devolvemos os resultados ao modelo.
            for chamada in chamadas:
                nome = chamada.name
                argumentos = dict(chamada.args)

                if verboso:
                    print(f"   [ferramenta] usando '{nome}' com {argumentos}")

                resultado = executar(nome, argumentos)

                # Anexamos o resultado como uma "function_response" no histórico.
                contents.append(
                    types.Content(
                        role="user",
                        parts=[
                            types.Part(
                                function_response=types.FunctionResponse(
                                    name=nome,
                                    response={"resultado": resultado},
                                )
                            )
                        ],
                    )
                )

        # Se chegamos aqui, estouramos o limite de rodadas sem resposta final.
        return (
            "Não consegui concluir após várias tentativas de usar ferramentas. "
            "Tente reformular a pergunta."
        )


def criar_agente_do_ambiente() -> Agente:
    """
    Cria um Agente lendo a chave e o modelo das variáveis de ambiente.

    Espera que o .env já tenha sido carregado (ver main.py). Lança um erro claro
    se a chave não estiver configurada.
    """
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key or api_key == "cole_sua_chave_aqui":
        raise RuntimeError(
            "Chave da API não encontrada. Copie .env.example para .env e "
            "preencha GEMINI_API_KEY com sua chave do Google AI Studio."
        )

    modelo = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
    return Agente(api_key=api_key, modelo=modelo)

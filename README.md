# 🤖 Agente de IA com Tool Use (Google Gemini)

Um agente de Inteligência Artificial em Python que conversa pelo terminal e
**decide autonomamente quando usar ferramentas** para responder melhor — a base
de qualquer sistema de agentes moderno.

> Projeto desenvolvido para fins de **aprendizado** e **portfólio acadêmico**,
> como primeiro passo rumo ao estudo de **sistemas multiagentes**.

---

## 📌 O que é este projeto?

Modelos de linguagem (LLMs), sozinhos, têm limitações: não sabem que horas são
agora, erram contas e não têm acesso a dados externos. A técnica de **tool use**
(uso de ferramentas) resolve isso dando ao modelo um "cardápio" de funções que
ele pode chamar quando precisar.

Neste projeto, o agente recebe uma pergunta e **decide sozinho**:

- responder diretamente (quando é só conversa), ou
- chamar uma das ferramentas disponíveis (calculadora, data/hora, análise de texto),
  pegar o resultado e então formular a resposta.

---

## 🧠 O conceito de *Tool Use* (e por que é a base de agentes)

Um **agente de IA** é um sistema que segue um ciclo de raciocínio:

```
  Pensar  ─▶  Agir  ─▶  Observar  ─▶  Pensar  ─▶ ... ─▶  Responder
 (decide)   (usa tool)  (lê o      (decide o
                         resultado)  próximo passo)
```

O **tool use** é o "Agir" desse ciclo. Sem ferramentas, o modelo só fala; com
ferramentas, ele **interage com o mundo** (faz cálculos, consulta o relógio,
processa dados, e — em projetos maiores — chama APIs, bancos de dados, etc.).

Por que isso é a **base de sistemas de agentes**?

- Um **agente** = LLM (raciocínio) + ferramentas (ação) + um loop que conecta os dois.
- Em **sistemas multiagentes**, cada agente é especializado e eles colaboram —
  e a comunicação entre agentes nada mais é do que **um agente usando o outro
  como ferramenta**. Ou seja: entender tool use é entender o tijolo fundamental.

Este projeto implementa exatamente esse loop de forma explícita e comentada,
para que o mecanismo fique transparente (não escondido por mágica de framework).

---

## ✨ Funcionalidades

- 💬 Conversa interativa pelo terminal.
- 🧭 O agente **decide autonomamente** qual ferramenta usar (ou nenhuma).
- 🔁 Loop de múltiplas rodadas: ele pode usar várias ferramentas até responder.
- 🧩 Arquitetura **extensível**: criar uma ferramenta nova é só escrever uma
  função e adicionar um decorador.
- 🔍 Modo verboso que mostra **quando** e **como** cada ferramenta é usada.

### Ferramentas incluídas

| Ferramenta        | O que faz                                                        |
| ----------------- | ---------------------------------------------------------------- |
| `calculadora`     | Avalia expressões matemáticas com segurança (sem `eval` perigoso).|
| `data_hora_atual` | Retorna data e/ou hora atual do sistema.                         |
| `analisar_texto`  | Conta palavras, conta caracteres ou busca quantas vezes uma palavra aparece. |

---

## 🛠️ Tecnologias

- **Python 3.9+**
- **[google-genai](https://pypi.org/project/google-genai/)** — SDK oficial do
  Google para a API Gemini.
- **[python-dotenv](https://pypi.org/project/python-dotenv/)** — carrega a chave
  de API a partir de um arquivo `.env`.
- **API gratuita do Google Gemini** (via Google AI Studio).

---

## 📂 Estrutura do projeto

```
agente-ferramentas/
├── main.py                 # Ponto de entrada: loop de conversa no terminal
├── agente.py               # O "cérebro": fala com o Gemini e roda o loop de tool use
├── ferramentas/
│   ├── __init__.py         # Importa/registra todas as ferramentas
│   ├── registro.py         # Sistema de registro (decorator) para adicionar tools
│   ├── calculadora.py      # Ferramenta de cálculo
│   ├── data_hora.py        # Ferramenta de data/hora
│   └── texto.py            # Ferramenta de análise de texto
├── .env.example            # Modelo de configuração (SEM a chave real)
├── .gitignore              # Ignora .env, venv, caches...
├── requirements.txt        # Dependências
└── README.md               # Este arquivo
```

---

## 🚀 Como instalar

> Pré-requisito: ter o **Python 3.9 ou superior** instalado.

**1. Clone o repositório (ou baixe os arquivos):**

```bash
git clone https://github.com/SEU_USUARIO/agente-ferramentas.git
cd agente-ferramentas
```

**2. Crie e ative um ambiente virtual (venv):**

```bash
# Windows (PowerShell)
python -m venv venv
.\venv\Scripts\Activate.ps1

# Linux / macOS
python3 -m venv venv
source venv/bin/activate
```

**3. Instale as dependências:**

```bash
pip install -r requirements.txt
```

---

## 🔑 Como configurar a chave de API

1. Pegue sua chave **gratuita** no Google AI Studio:
   👉 https://aistudio.google.com/app/apikey

2. Crie o arquivo `.env` a partir do exemplo:

   ```bash
   # Windows (PowerShell)
   Copy-Item .env.example .env

   # Linux / macOS
   cp .env.example .env
   ```

3. Abra o `.env` e cole sua chave:

   ```env
   GEMINI_API_KEY=sua_chave_real_aqui
   ```

> 🔒 **Segurança:** o arquivo `.env` está no `.gitignore` e **nunca** deve ser
> enviado ao GitHub. A chave fica só na sua máquina. O `.env.example` (sem chave)
> serve apenas para mostrar o formato esperado.

---

## ▶️ Como rodar

Com a venv ativada e o `.env` configurado:

```bash
python main.py
```

Exemplo de uso:

```
============================================================
  Agente de IA com Tool Use (Google Gemini)
  Pergunte algo. Digite 'sair' para encerrar.
============================================================

Você: quanto é 15 * (3 + 4)?
   [ferramenta] usando 'calculadora' com {'expressao': '15 * (3 + 4)'}

Agente: O resultado de '15 * (3 + 4)' é 105.

Você: que horas são?
   [ferramenta] usando 'data_hora_atual' com {'formato': 'hora'}

Agente: Agora são 14:32:08.

Você: quantas palavras tem "agentes de IA são incríveis"?
   [ferramenta] usando 'analisar_texto' com {'texto': 'agentes de IA são incríveis', 'operacao': 'contar_palavras'}

Agente: O texto "agentes de IA são incríveis" tem 5 palavras.

Você: sair
Até mais!
```

---

## ➕ Como adicionar uma nova ferramenta

A arquitetura foi pensada para isso ser trivial. Em 3 passos:

**1.** Crie um arquivo em `ferramentas/`, por exemplo `ferramentas/saudacao.py`:

```python
from .registro import registrar

@registrar({
    "name": "saudar",
    "description": "Gera uma saudação personalizada para uma pessoa.",
    "parameters": {
        "type": "object",
        "properties": {
            "nome": {"type": "string", "description": "Nome da pessoa."}
        },
        "required": ["nome"],
    },
})
def saudar(nome: str) -> str:
    return f"Olá, {nome}! Seja bem-vindo(a)."
```

**2.** Registre o import em `ferramentas/__init__.py`:

```python
from . import saudacao  # noqa: F401
```

**3.** Pronto! Rode `python main.py` — o agente já saberá usar a nova ferramenta.

---

## 🧭 Próximos passos (ideias de evolução)

- Adicionar **memória de conversa** (manter o histórico entre perguntas).
- Criar uma ferramenta que consulta uma **API real** (clima, câmbio, Wikipedia).
- Evoluir para um **sistema multiagente**: um agente "roteador" que delega a
  agentes especialistas — cada um com suas próprias ferramentas.

---

## 📚 Contexto acadêmico

Projeto criado como introdução prática a **agentes de IA** e **tool use**, com o
objetivo de construir base para a pesquisa em **sistemas multiagentes** (mestrado).
O foco aqui é a **clareza didática**: o loop de raciocínio do agente é explícito
e comentado, em vez de escondido por abstrações de frameworks.

---

## 📝 Licença

Livre para uso educacional. Sinta-se à vontade para estudar, modificar e expandir.

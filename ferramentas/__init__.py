"""
Pacote de ferramentas do agente.

Ao importar este pacote, importamos cada módulo de ferramenta. Esse import é o
que "dispara" os decoradores @registrar(...), populando o dicionário central
FERRAMENTAS. Em outras palavras: basta importar o módulo para a ferramenta
ficar disponível ao agente.

>>> PARA ADICIONAR UMA NOVA FERRAMENTA <<<
  1. Crie um arquivo novo em ferramentas/, ex.: clima.py
  2. Escreva sua função e decore com @registrar({...})
  3. Adicione uma linha de import aqui embaixo: "from . import clima"
  Pronto — o agente já saberá usá-la.
"""

from . import calculadora  # noqa: F401  (importado pelo efeito de registro)
from . import data_hora    # noqa: F401
from . import texto        # noqa: F401

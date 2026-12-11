# Exercício: criar um chat com histórico

Hoje o projeto faz **uma pergunta por execução**. Este tutorial ensina a transformá-lo em uma conversa. Você vai editar **dois arquivos**, nesta ordem. O código abaixo é o **conteúdo completo** que cada arquivo terá ao terminar o exercício; não misture trechos de um arquivo com o outro.

## Antes de editar: quem faz o quê?

| Arquivo | Trabalho dele |
| --- | --- |
| `ia_learning/gemini.py` | Fala com o SDK do Google: cria o chat e envia mensagens. |
| `app.py` | Lê a chave, recebe perguntas no terminal, repete até `sair` e mostra respostas. |

O objeto `chat` guarda o histórico **enquanto o programa está aberto**. Por isso, ele será criado uma vez, antes do `while`, e usado em todas as perguntas.

## Passo 1 — Edite somente `ia_learning/gemini.py`

Abra **`ia_learning/gemini.py`**. Substitua todo o conteúdo desse arquivo por:

```python
"""Funções de conversa com o Gemini."""

from google import genai


def criar_chat(client: genai.Client):
    """Cria uma conversa usando o cliente já aberto."""
    return client.chats.create(model="gemini-3.5-flash-lite")


def enviar_mensagem(chat, pergunta: str) -> str:
    """Envia uma pergunta à conversa existente."""
    resposta = chat.send_message(pergunta)
    return resposta.text or "O modelo não retornou texto."
```

Salve o arquivo. **Pare aqui e observe:** `criar_chat()` cria a conversa; `enviar_mensagem()` recebe a conversa que já existe. Este arquivo não lê o teclado, não contém `while` e não lê o `.env`.

## Passo 2 — Edite somente `app.py`

Agora abra **`app.py`**, na raiz do projeto. Substitua todo o conteúdo desse arquivo por:

```python
"""Conversa com o Gemini pelo terminal."""

import os

from dotenv import load_dotenv
from google import genai

from ia_learning.gemini import criar_chat, enviar_mensagem


def main() -> None:
    load_dotenv()

    chave = os.getenv("GEMINI_API_KEY")
    if not chave:
        raise SystemExit(
            "GEMINI_API_KEY não encontrada. Preencha o arquivo .env na raiz do projeto."
        )

    with genai.Client(api_key=chave) as client:
        chat = criar_chat(client)

        while True:
            pergunta = input("Pergunte ao Gemini (ou digite sair): ").strip()

            if pergunta.lower() == "sair":
                break

            if not pergunta:
                print("Digite uma pergunta para continuar.")
                continue

            resposta = enviar_mensagem(chat, pergunta)
            print("\nResposta:\n")
            print(resposta)


if __name__ == "__main__":
    main()
```

Salve o arquivo. **Só este arquivo tem `while`, `input()` e `load_dotenv()`.** O `with` mantém o cliente aberto até você digitar `sair`. A linha `chat = criar_chat(client)` fica **fora e antes do `while`**, para todas as perguntas usarem o mesmo histórico.

## Passo 3 — Execute; não edite nenhum arquivo

Na raiz do projeto, com o ambiente virtual ativado, rode:

```bash
python app.py
```

Digite `Meu nome é Ana` e pressione Enter. Depois digite `Qual é meu nome?`. A segunda resposta deve considerar a primeira mensagem. Digite `sair` para encerrar. Se executar `python app.py` novamente, um chat novo começará; este exercício ainda não salva conversas em disco.

## Resumo do fluxo

```text
app.py lê .env
  └─ abre o cliente Google
      └─ gemini.py cria um chat (uma vez)
          └─ app.py recebe perguntas no while
              └─ gemini.py envia cada pergunta ao mesmo chat
```

Referência: [Chats no Google Gen AI SDK para Python](https://googleapis.github.io/python-genai/#chats).

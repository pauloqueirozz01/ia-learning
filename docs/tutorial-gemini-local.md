# Tutorial: primeira chamada ao Gemini no Python local

Este guia adapta a aula da Alura feita no Google Colab para um projeto Python executado no seu computador. Você precisa de uma chave de API criada no [Google AI Studio](https://aistudio.google.com/app/apikey). Não cole a chave no código, em mensagens, prints ou commits.

## 1. Preparar o Python

Na raiz do projeto, crie um ambiente virtual e instale as dependências:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

No Windows PowerShell, a ativação é `.venv\Scripts\Activate.ps1`. O ambiente virtual mantém as bibliotecas deste projeto separadas das demais instalações de Python. `google-genai` é o SDK do Google; `python-dotenv` lê o arquivo `.env`.

## 2. Guardar a chave

O Colab usa `userdata.get(...)` para ler um Secret. Fora do Colab, este projeto usa um arquivo `.env` local. Preencha o arquivo `.env` na raiz:

```dotenv
GEMINI_API_KEY=sua_chave_real
```

O nome à esquerda deve ser exatamente `GEMINI_API_KEY`, pois é o nome lido por `app.py`. O SDK atual também aceita `GOOGLE_API_KEY`; se ambas estiverem definidas e o cliente ler as variáveis automaticamente, `GOOGLE_API_KEY` tem prioridade. Este projeto passa a chave explicitamente ao cliente para evitar essa ambiguidade. O nome do Secret do Colab, como `GEMINI_API_KEY_2`, era apenas o identificador escolhido no cofre do Colab, não um requisito da API.

O `.gitignore` impede que um `.env` ainda não versionado entre no Git. O `.env.example` mostra o formato sem revelar a chave. Se a chave já tiver sido publicada em um commit ou outro lugar, removê-la do arquivo não basta: gere outra chave no AI Studio.

## 3. Entender o código

Em `app.py`, `load_dotenv()` lê o `.env` e coloca seus valores nas variáveis de ambiente do processo Python:

```python
import os
from dotenv import load_dotenv

load_dotenv()
chave = os.getenv("GEMINI_API_KEY")
```

Esse `chave` é mostrado apenas para explicar a leitura; não imprima seu valor. No programa real, `app.py` verifica se a variável existe antes de chamar o módulo `ia_learning/gemini.py`.

O programa passa a chave lida do ambiente ao cliente. A chamada essencial é:

```python
from google import genai

with genai.Client(api_key=chave) as client:
    resposta = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents="O que é inteligência artificial?",
    )
print(resposta.text)
```

`genai.Client()` cria a conexão configurada pela chave; `generate_content()` envia o conteúdo ao modelo; `resposta.text` traz o texto retornado. O bloco `with` fecha o cliente ao terminar. O código completo do projeto pede a pergunta no terminal, para você experimentar mensagens diferentes.

**Diferença para a aula:** no Colab, a sequência era `userdata.get(...)` → `os.environ["GOOGLE_API_KEY"]` → `genai.Client()`. Aqui é `.env` → `load_dotenv()` → `os.getenv("GEMINI_API_KEY")` → `genai.Client(api_key=chave)`. O módulo `google.colab` só existe no ambiente Colab; por isso foi retirado de `app.py`. O SDK reconhece tanto `GEMINI_API_KEY` quanto `GOOGLE_API_KEY` quando a chave não é passada explicitamente.

## 4. Executar e resolver problemas comuns

```bash
python app.py
```

Se aparecer `ModuleNotFoundError`, ative o ambiente virtual e repita a instalação. Se aparecer a mensagem `GEMINI_API_KEY não encontrada`, confira o nome do arquivo e da variável e execute o comando a partir da raiz do projeto. Erros de autenticação indicam que a chave pode estar incorreta, desativada ou sem acesso à API; confira no AI Studio. Erros de limite dependem das regras da conta e do modelo. O modelo da aula, `gemini-2.5-flash`, retornou 404 para uma chave nova; o projeto usa agora `gemini-3.5-flash-lite`, indicado pela própria API. Se esse modelo também deixar de estar disponível para sua conta, consulte a [lista atual de modelos](https://ai.google.dev/gemini-api/docs/models) e altere `model=` em `ia_learning/gemini.py`.

## 5. Onde colocar o próximo código

Adicione funções relacionadas ao Gemini em `ia_learning/`. Se criar outros provedores ou tarefas, separe-os em módulos novos nesse pacote. Deixe `app.py` apenas com a entrada do programa. Guarde material explicativo em `docs/`, testes futuros em `tests/` e dados locais em `data/` quando necessários. Os scripts em `sintaxe-basica/` continuam sendo exercícios independentes.

Para iniciar o versionamento, se este diretório ainda não for um repositório Git:

```bash
git init
git status
git add README.md docs app.py ia_learning sintaxe-basica requirements.txt .gitignore .env.example
git commit -m "Inicia projeto local com Gemini"
```

Confirme com `git status` que `.env` e `.venv/` não aparecem entre os arquivos preparados. Depois, crie um repositório no GitHub e conecte-o conforme as instruções exibidas pelo GitHub. Nunca use `git add -f .env`.

## Referências

- [Guia inicial da API Gemini](https://ai.google.dev/gemini-api/docs/get-started)
- [Documentação do SDK Google Gen AI para Python](https://googleapis.github.io/python-genai/)
- [Modelos disponíveis](https://ai.google.dev/gemini-api/docs/models)

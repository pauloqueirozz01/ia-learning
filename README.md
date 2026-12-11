# IA Learning

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![IA](https://img.shields.io/badge/IA-Gemini-8E75B2?logo=googlegemini&logoColor=white)
![Git](https://img.shields.io/badge/Git-versionamento-F05032?logo=git&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-reposit%C3%B3rio-181717?logo=github&logoColor=white)
![Google Colab](https://img.shields.io/badge/Google-Colab-F9AB00?logo=googlecolab&logoColor=white)

Projeto de aprendizado de Python e inteligência artificial, inspirado na aula da Alura sobre a primeira conexão com o Gemini no Google Colab. Aqui, a mesma ideia roda localmente pelo terminal, com a chave do Google AI Studio guardada em `.env`.

## Começar

Requer Python 3.10 ou superior e uma chave de API do [Google AI Studio](https://aistudio.google.com/app/apikey).

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Abra o arquivo `.env` já criado e coloque sua chave após o sinal de igual, sem aspas:

```dotenv
GEMINI_API_KEY=cole_sua_chave_aqui
```

Execute na raiz do projeto:

```bash
python app.py
```

Digite uma pergunta quando o programa solicitar. A chamada usa a API pela internet e pode estar sujeita a limites ou cobranças da sua conta. Consulte as condições atuais no [Google AI Studio](https://aistudio.google.com/).

## Estrutura

```text
.
├── app.py                 # Inicia o programa e lê o .env
├── ia_learning/
│   ├── __init__.py
│   └── gemini.py          # Chamada à API do Gemini
├── sintaxe-basica/        # Exercícios independentes de Python
├── docs/
│   └── tutorial-gemini-local.md
├── .env                   # Chave local; ignorada pelo Git
├── .env.example           # Modelo público, sem chave real
├── .gitignore
└── requirements.txt
```

Em projetos Python de IA, é comum deixar o ponto de entrada na raiz, o código reutilizável em um pacote (aqui, `ia_learning/`), experimentos e exercícios separados, testes em `tests/`, documentação em `docs/` e dados em `data/` quando surgirem. Modelos e arquivos grandes exigem uma decisão própria de armazenamento; não devem ser adicionados ao Git sem necessidade. Esta estrutura é um ponto de partida, não uma regra obrigatória.

O tutorial em [docs/tutorial-gemini-local.md](docs/tutorial-gemini-local.md) explica cada linha importante, a diferença entre os Secrets do Colab e o `.env` local, e os próximos passos com Git e GitHub.

Para evoluir o exemplo para uma conversa com histórico, siga o exercício em [docs/tutorial-chat.md](docs/tutorial-chat.md). Ele indica exatamente o que editar em `app.py` e em `ia_learning/gemini.py`.

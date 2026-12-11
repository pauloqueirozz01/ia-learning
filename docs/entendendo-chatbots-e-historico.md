# Entendendo a interação dinâmica com chatbots e o histórico de mensagens

Como no exemplo primário, utilizamos o método generateContent do objeto models, mas isso seria para gerar um conteúdo pontual, o que é legal para primeiro teste, mas que podemos fazer melhor, utilizando literalmente a criação de um ChatBot.

Para isso, vamos substituir no código do arquivo `ia_learning/gemini.py`,
o models => chat,
e o generateContent => create()

```python
from google import genai

with genai.Client(api_key=chave) as client:
    resposta = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents="O que é inteligência artificial?",
    )
print(resposta.text)
```

"""Acesso ao Gemini por meio do Google Gen AI SDK."""

from google import genai

def criar_chat(client:genai.Client):
    # apenas criamos o chat aqui dentro da função
    return client.chats.create(
        model="gemini-3.5-flash-lite"
    )
    
def enviar_mensagem(chat, pergunta:str) -> str:
    # temos outra função responsável por manter o chat aberto, 
    # enviando a mensagem e fazendo o chat utilizar para cada pergunta
    resposta = chat.send_message(pergunta)
    return resposta.text or "O modelo  não retornou texto." 

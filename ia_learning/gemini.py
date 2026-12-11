"""Acesso ao Gemini por meio do Google Gen AI SDK."""

from google import genai


def perguntar(conteudo: str, chave: str) -> str:
    """Envia uma pergunta ao Gemini e devolve o texto da resposta."""
    with genai.Client(api_key=chave) as client:
        resposta = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=conteudo,
        )

    return resposta.text or "O modelo não retornou texto."

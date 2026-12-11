"""Ponto de entrada para a primeira conversa com o Gemini."""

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
                break;
            if not pergunta:
                print("Digite uma mensagem para continuar.")
                continue

            resposta = enviar_mensagem(chat, pergunta);
            print(f"""
            Resposta:
            {resposta}
            """)

if __name__ == "__main__":
    main()

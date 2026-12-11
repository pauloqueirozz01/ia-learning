"""Ponto de entrada para a primeira conversa com o Gemini."""

import os

from dotenv import load_dotenv

from ia_learning.gemini import perguntar


def main() -> None:
    load_dotenv()

    chave = os.getenv("GEMINI_API_KEY")
    if not chave:
        raise SystemExit(
            "GEMINI_API_KEY não encontrada. Preencha o arquivo .env na raiz do projeto."
        )

    pergunta = input("Pergunte ao Gemini: ").strip()
    if not pergunta:
        raise SystemExit("Digite uma pergunta para continuar.")

    print("\nResposta:\n")
    print(perguntar(pergunta, chave))


if __name__ == "__main__":
    main()

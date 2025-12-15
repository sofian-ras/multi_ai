from ai_clients.gemini_client import ask_gemini

def main():
    print("=== Multi-AI (Gemini Test) ===")
    prompt = input("Entre ton prompt : ")

    print("\n⏳ Réponse de Gemini...\n")
    answer = ask_gemini(prompt)

    print("🤖 Gemini :\n")
    print(answer)

if __name__ == "__main__":
    main()

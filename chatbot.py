from dotenv import load_dotenv
from crawler import crawl_authenticated_site
from rag import build_knowledge_base, ask_question
from doc_writer import save_to_docx

load_dotenv()

def chatbot():
    print("=== AI Research Chatbot ===")

    url = input("Enter URL: ")

    print("[INFO] Reading content...")
    text = crawl_authenticated_site(url)

    index, chunks, embedder = build_knowledge_base(text)

    last_answer = ""

    while True:
        user_input = input("\nYou: ")

        if user_input.lower() in ["exit", "quit"]:
            break

        if "save" in user_input.lower() and "doc" in user_input.lower():
            save_to_docx(last_answer)
            print("[Saved] Document created")
            continue

        if user_input.lower() == "summarize":
            user_input = "Provide a structured summary."

        last_answer = ask_question(index, chunks, embedder, user_input)
        print("\nBot:", last_answer)

if __name__ == "__main__":
    chatbot()

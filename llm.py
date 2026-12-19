from dotenv import load_dotenv
from langchain_groq import ChatGroq
from rag import search_documents

# Load API key
load_dotenv()

# Connect AI model
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)

# Generate answer
def ask(question):

    chunks = search_documents(question)

    if not chunks:
        return "Information not found."

    context = "\n\n".join(chunks)

    prompt = f"""
    You are a health insurance assistant.

    Answer only using the given context.
    Give short and simple answers.

    If the answer is not available,
    say "Information not found."

    Context:
    {context}

    Question:
    {question}
    """

    response = llm.invoke(prompt)

    return response.content


# Test chatbot
if __name__ == "__main__":

    while True:
        question = input("\nYou: ")

        if question.lower() == "exit":
            break

        print("\nAI:", ask(question))
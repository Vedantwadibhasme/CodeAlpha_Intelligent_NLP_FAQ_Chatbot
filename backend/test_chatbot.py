
from chatbot import SemanticFAQEngine

engine = SemanticFAQEngine()

sample_faqs = [
    {
        "id": 1,
        "question": "How can I reset my password?",
        "answer": "Go to the login page and click Forgot Password.",
        "category": "Account"
    },
    {
        "id": 2,
        "question": "What are your business hours?",
        "answer": "Our support team is available from 9 AM to 6 PM.",
        "category": "General"
    },
    {
        "id": 3,
        "question": "How can I contact customer support?",
        "answer": "You can contact our support team through email.",
        "category": "Support"
    }
]

engine.load_faqs(sample_faqs)

while True:
    question = input("\nAsk a question (type exit to stop): ")

    if question.lower() == "exit":
        break

    response = engine.get_response(question)

    print("\nBOT:", response["answer"])
    print("Confidence:", response["confidence"])
    print("Matched FAQ:", response["matched"])
    print("Suggestions:", response["suggestions"])

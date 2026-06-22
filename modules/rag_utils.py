
knowledge = ""

def process_text(text):
    global knowledge
    knowledge = text

def answer_question(question):
    if not knowledge:
        return "Please upload a document first."
    return f"Answer based on uploaded document: {knowledge[:500]}"

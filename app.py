from flask import Flask, render_template, request, session, redirect
import os
from rag.pdf_loader import load_pdf
from rag.chunking import create_chunks
from rag.embeddings import get_embeddings
from rag.vector_store import create_vector_store
from rag.chatbot import ask_gemini
import os

app = Flask(__name__)
app.secret_key = "documentchatbot"

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

vector_store = None


@app.route("/")
def home():

    if "chat_history" not in session:
        session["chat_history"] = []

    return render_template(
        "index.html",
        chat_history=session["chat_history"]
    )


@app.route("/chat", methods=["POST"])
def chat():

    global vector_store

    pdf = request.files.get("pdf")
    question = request.form.get("question")

    # Agar PDF upload hui hai to vector database banao
    if pdf and pdf.filename != "":

        pdf_path = os.path.join(
            app.config["UPLOAD_FOLDER"],
            pdf.filename
        )

        pdf.save(pdf_path)

        text = load_pdf(pdf_path)

        if not text:
            return "PDF read nahi ho payi."

        chunks = create_chunks(text)

        embeddings = get_embeddings()

        vector_store = create_vector_store(
            chunks,
            embeddings
        )

    # Default context
    context = ""

    # Agar PDF upload hai to usme search karo
    if vector_store is not None:

        docs = vector_store.similarity_search(
            question,
            k=3
        )

        for doc in docs:
            context += doc.page_content + "\n\n"

    # Gemini se answer lo
    answer = ask_gemini(
        context,
        question
    )

    # Chat History
    history = session.get(
        "chat_history",
        []
    )

    history.append({
        "question": question,
        "answer": answer
    })

    session["chat_history"] = history

    return render_template(
        "index.html",
        chat_history=history
    )


@app.route("/clear")
def clear_chat():

    session.pop(
        "chat_history",
        None
    )

    return redirect("/")


@app.route("/new_chat")
def new_chat():

    session.pop(
        "chat_history",
        None
    )

    return redirect("/")



if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
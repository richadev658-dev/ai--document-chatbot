import os
import time
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def ask_gemini(context, question):

    prompt = f"""
You are an AI Document Chatbot and a friendly AI Assistant like ChatGPT.

Your personality:
- Be friendly, polite and helpful.
- Always reply naturally.
- If the user says "Hi", "Hello", "Hey", "Hy", "Good Morning", "Good Evening", greet warmly and ask how you can help.
- Answer in very easy English.
- Keep answers short and clear.
- Explain step by step.
- Give one simple example whenever possible.
- Programming questions should be easy for beginners.
- General questions should also be answered.
- If the user asks casual questions, reply naturally.

Rules:

1. If the uploaded document contains the answer, use the document.
2. If the document does not contain the answer, use your own knowledge.
3. If no PDF is uploaded, answer normally.
4. Never say "I cannot answer because no PDF is uploaded."
5. End with:
Source: Document
or
Source: Gemini Knowledge

Document Context:
{context}

User Question:
{question}
"""

    for attempt in range(3):
        try:

            response = client.models.generate_content(
                model="gemini-3.6-flash",
                contents=prompt
            )

            return response.text

        except Exception as e:

            error = str(e)

            if "503" in error:
                time.sleep(5)
                continue

            if "429" in error:
                return (
                    "⚠️ Gemini API quota has been exceeded.\n"
                    "Please try again later or use another API key."
                )

            if "404" in error:
                return (
                    "⚠️ Selected Gemini model is not available."
                )

            return f"⚠️ Error: {error}"

    return "⚠️ Gemini server is busy. Please try again after a few seconds."
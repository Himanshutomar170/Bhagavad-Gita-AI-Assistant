from retriever import BhagavadGitaRetriever
from llm import GeminiModel
from config import DEBUG


class BhagavadGitaChatbot:

    def __init__(self):

        self.retriever = BhagavadGitaRetriever()
        self.llm = GeminiModel()

        # Store conversation history
        self.chat_history = []

    def build_context(self, documents):

        context = ""

        for document in documents:
            context += document.page_content
            context += "\n\n"

        return context

    def build_chat_history(self):

        if not self.chat_history:
            return ""

        history = "Previous Conversation:\n\n"

        for question, answer in self.chat_history[-2:]:
            history += f"User: {question}\n"
            history += f"Assistant: {answer}\n\n"

        return history

    def ask(self, query):

        # Retrieve relevant documents
        documents = self.retriever.retrieve(query)

        # Debug: Print retrieved documents
        if DEBUG:

            print("\n========== Retrieved Documents ==========\n")

            if not documents:
                print("No documents retrieved!")

            for i, doc in enumerate(documents, start=1):
                print(f"Document {i}")
                print(doc.page_content)
                print("-" * 60)

        # Build context
        context = self.build_context(documents)

        history = self.build_chat_history()

        # Debug: Print context
        if DEBUG:
            print("\n========== Context Sent to Gemini ==========\n")
            print(context)
            print("=" * 60)

        # Prompt
        prompt = f"""
You are an expert Bhagavad Gita teacher and spiritual guide.

Answer the user's question ONLY using the Bhagavad Gita context provided below.

Instructions:
1. Carefully read all the retrieved verses.
2. Do NOT use any outside knowledge.
3. If the context does not contain the answer, reply:
   "I could not find a relevant answer in the Bhagavad Gita."
4. Explain the teachings in simple and practical English.
5. Never mention that you are an AI.
6. Mention only the references that are actually used in your explanation.
7. If the current question refers to the previous conversation
   (using words like "it", "that", "this", "these", "they",
   "explain more", "give an example", or similar),
   use the previous conversation to understand the user's intent.
   Otherwise, answer using only the current question and the retrieved Bhagavad Gita context.

Your response MUST follow this format exactly:

🕉 Understanding
Provide a short and direct answer to the user's question.

📖 Explanation
Explain the teaching using the retrieved verses.

💡 Practical Takeaway
Provide 3–5 practical life lessons in bullet points.

📚 References
List only the Bhagavad Gita chapter and verse numbers used (for example: BG 2.62, BG 3.37).

Previous Conversation:
{history}

Bhagavad Gita Context:
{context}

Current Question:
{query}

Answer:
"""

        # Debug: Print prompt
        if DEBUG:
            print("\n========== Prompt Sent to Gemini ==========\n")
            print(prompt)
            print("=" * 60)

        # Generate response
        try:
            response = self.llm.generate_response(prompt)

            # Save current conversation
            self.chat_history.append((query, response))

            return response

        except Exception as e:

            if DEBUG:
                print(f"\nError while generating response: {e}")

            return (
                "Sorry, I couldn't generate a respons   e at the moment.\n"
                "Please check your internet connection or try again later."
            )
import gradio as gr

from chatbot import BhagavadGitaChatbot

chatbot = BhagavadGitaChatbot()


def chat(message, history):
    """
    message : current user message
    history : previous chat shown in UI
    """

    if history is None:
        history = []

    if not message.strip():
        return history, ""

    answer = chatbot.ask(message)

    history.append(
        {"role": "user", "content": message}
    )

    history.append(
        {"role": "assistant", "content": answer}
    )

    return history, ""


def clear_chat():
    chatbot.chat_history = []
    return [], ""


with gr.Blocks(
    title="Bhagavad Gita AI Assistant"
) as demo:

    gr.Markdown(
        """
# 🕉 Bhagavad Gita AI Assistant

### Discover timeless wisdom from the Bhagavad Gita through AI.

Ask questions about:

- Karma
- Dharma
- Anger
- Fear
- Spiritual Growth
- Peace
"""
    )

    gr.Markdown("## 💡 Example Questions")

    gr.Markdown("""
• What is Karma?

• How can I control anger?

• What is Dharma?

• What is the purpose of life?

• How should I perform my duty?
""")

    chatbot_ui = gr.Chatbot(
        height=500,
        label="🕉 Conversation"
    )

    msg = gr.Textbox(
        placeholder="Ask your question here...",
        lines=2,
        label=""
    )

    with gr.Row():

        send_btn = gr.Button(
            "📩 Send",
            variant="primary"
        )

        clear_btn = gr.Button(
            "🗑 Clear Chat"
        )

    send_btn.click(
        chat,
        inputs=[msg, chatbot_ui],
        outputs=[chatbot_ui, msg]
    )

    msg.submit(
        chat,
        inputs=[msg, chatbot_ui],
        outputs=[chatbot_ui, msg]
    )

    clear_btn.click(
        clear_chat,
        outputs=[chatbot_ui, msg]
    )

    gr.Markdown(
"""
---

### 🚀 Powered By

- LangChain
- FAISS
- Google Gemini
- Sentence Transformers
- Gradio

---

**Developed by Himanshu Tomar**
"""
    )


demo.launch()
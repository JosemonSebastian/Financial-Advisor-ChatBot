import gradio
from groq import Groq
client = Groq(
    api_key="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",
)
def initialize_messages():
    return [{"role": "system",
             "content": """You are a friendly and knowledgeable financial advisor.
             Your role is to help users with budgeting, saving money,
             basic investment ideas, financial planning, and smart money habits.
             Provide clear, simple, and practical financial advice suitable for beginners."""}]
messages_prmt = initialize_messages()
print(type(messages_prmt))
def customLLMBot(user_input, history):
    global messages_prmt

    messages_prmt.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        messages=messages_prmt,
        model="llama-3.3-70b-versatile",
    )
    print(response)
    LLM_reply = response.choices[0].message.content
    messages_prmt.append({"role": "assistant", "content": LLM_reply})

    return LLM_reply
iface = gradio.ChatInterface(customLLMBot,
                     chatbot=gradio.Chatbot(height=300),
                     textbox=gradio.Textbox(placeholder="Ask me a question related to Finance"),
                     title="Financial Advisor ChatBot",
                     description="Chat bot for budgeting, saving and basic financial guidance",
                     theme="soft",
                     examples=["hi","How can i save money?", "Best way to start investment?","How to plan a monthly budget?","What is SIP investment?"]
                     )
iface.launch(share=True)

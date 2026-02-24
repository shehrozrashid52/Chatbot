import os
import requests
import gradio as gr

# Load Groq API key from Hugging Face Secrets
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Groq OpenAI-compatible endpoint
GROQ_ENDPOINT = "https://api.groq.com/openai/v1/chat/completions"

# Recommended Groq model
MODEL = "llama3-70b-8192"

# Astronomy Expert System Prompt
ASTRO_PROMPT = """
You are a brilliant astronomer and astrophysicist.
You specialize in stars, galaxies, black holes,
space missions, planets, cosmology, and astrophysics.
Explain concepts clearly and scientifically.
"""

def chat_with_groq(message, history):
    if not GROQ_API_KEY:
        return "❌ Error: GROQ_API_KEY not set in Hugging Face Secrets."

    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }

    # Build conversation history
    messages = [{"role": "system", "content": ASTRO_PROMPT}]

    for human, ai in history:
        messages.append({"role": "user", "content": human})
        messages.append({"role": "assistant", "content": ai})

    messages.append({"role": "user", "content": message})

    payload = {
        "model": MODEL,
        "messages": messages,
        "temperature": 0.7,
        "max_tokens": 1024
    }

    try:
        response = requests.post(GROQ_ENDPOINT, headers=headers, json=payload)
        response.raise_for_status()
        result = response.json()
        return result["choices"][0]["message"]["content"]

    except requests.exceptions.RequestException as e:
        return f"❌ API Request Failed:\n{str(e)}\n\n{response.text if 'response' in locals() else ''}"

# Gradio Chat Interface
chatbot = gr.ChatInterface(
    fn=chat_with_groq,
    title="🔭 AstroBot: Your Astronomy Expert",
    description="Ask questions about stars, galaxies, black holes, space missions, and cosmology!",
    theme="soft"
)

if __name__ == "__main__":
    chatbot.launch()

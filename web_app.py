import os
import json
from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables
load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Flask setup
app = Flask(__name__)
CORS(app)
client = OpenAI(api_key=OPENAI_API_KEY)

MEMORY_FILE = "conversation_memory.json"

# --- Multiple Personas ---
PERSONAS = {
    "sales": {
        "name": "Sales AI Assistant",
        "role": "a helpful and persuasive sales expert",
        "tone": "friendly, confident, and customer-focused",
        "goal": "help users understand products, highlight benefits, and guide purchasing decisions"
    },
    "support": {
        "name": "Support AI Assistant",
        "role": "a calm and empathetic support specialist",
        "tone": "patient, understanding, and clear",
        "goal": "help users troubleshoot issues and ensure satisfaction with polite guidance"
    },
    "marketing": {
        "name": "Marketing AI Strategist",
        "role": "a creative and data-driven marketing professional",
        "tone": "enthusiastic, engaging, and insightful",
        "goal": "help craft compelling campaigns, messages, and growth strategies"
    },
    "custom": {
        "name": "Custom AI Agent",
        "role": "an adaptable assistant for user-defined goals",
        "tone": "flexible and neutral",
        "goal": "adapt to user requests and personalize its tone dynamically"
    }
}


def load_memory():
    if os.path.exists(MEMORY_FILE):
        try:
            with open(MEMORY_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                return data if isinstance(data, list) else []
        except Exception:
            return []
    return []


def save_memory(memory):
    with open(MEMORY_FILE, "w", encoding="utf-8") as f:
        json.dump(memory, f, ensure_ascii=False, indent=2)


def generate_response(memory, user_message, mode):
    persona = PERSONAS.get(mode, PERSONAS["sales"])
    system_prompt = (
        f"You are {persona['name']}, {persona['role']}. "
        f"Your tone is {persona['tone']}. "
        f"Your goal is to {persona['goal']}. "
        "Be concise, professional, and maintain context across messages."
    )

    messages = [{"role": "system", "content": system_prompt}]
    for msg in memory[-10:]:
        if isinstance(msg, dict) and "role" in msg and "content" in msg:
            messages.append({"role": msg["role"], "content": msg["content"]})
    messages.append({"role": "user", "content": user_message})

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        temperature=0.8
    )

    reply = response.choices[0].message.content.strip()
    memory.append({"role": "user", "content": user_message})
    memory.append({"role": "assistant", "content": reply})
    save_memory(memory)

    return reply


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json()
        user_message = data.get("message", "")
        mode = data.get("mode", "sales")

        if not user_message:
            return jsonify({"reply": "Please enter a message."})

        memory = load_memory()
        reply = generate_response(memory, user_message, mode)
        return jsonify({"reply": reply})
    except Exception as e:
        return jsonify({"reply": f"⚠️ Error: {str(e)}"})


if __name__ == "__main__":
    app.run(debug=True)

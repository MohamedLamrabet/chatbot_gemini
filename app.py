from flask import Flask, render_template, request, jsonify
from google import genai
from dotenv import dotenv_values
from pathlib import Path

app = Flask(__name__)

config = dotenv_values(Path(__file__).resolve().parent / ".env")
api_key = config.get("GEMINI_API_KEY")
if not api_key:
    raise RuntimeError("Définissez GEMINI_API_KEY dans le fichier .env à côté de app.py")
client = genai.Client(api_key=api_key)

previous_interaction_id = None

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chatbot():
    global previous_interaction_id

    data = request.get_json()
    message = data.get("message", "").strip()

    if not message:
        return jsonify({"error": "Le message ne peut pas être vide."}), 400
    try:
        if previous_interaction_id:
            interaction = client.interactions.create(
                model="gemini-3.6-flash",
                input=message,
                previous_interaction_id=previous_interaction_id
            )
        else:
            interaction = client.interactions.create(
                model="gemini-3.6-flash",
                input=message
            )

        previous_interaction_id = interaction.id

        return jsonify({"response": interaction.output_text})

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)

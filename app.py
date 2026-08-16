from flask import Flask, render_template, request, jsonify
from chatbot import find_best_match, load_faq_data, contextual_responses
from database import init_db, save_chat, get_chat_history

app = Flask(__name__)
faq_data = load_faq_data()
init_db()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/history")
def history():
    chat_history = get_chat_history()
    return render_template("history.html", chat_history=chat_history)

@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json()
        if not data or "message" not in data:
            return jsonify({"response": "Please enter a valid message."}), 400
        user_message = data.get("message", "").strip()
        if not user_message:
            return jsonify({"response": "Please enter a message."}), 400
        normalized_message = user_message.lower()
        if normalized_message in contextual_responses:
            response = contextual_responses[normalized_message]
        else:
            best_match = find_best_match(user_message, faq_data)
            if best_match:
                response = best_match["answer"]
            else:
                response = "Sorry, I couldn't find an answer to your question. Please contact our customer support team."
        save_chat(user_message, response)
        return jsonify({"response": response})
    except Exception:
        return jsonify({"response": "Sorry, something went wrong. Please try again later."}), 500

if __name__ == "__main__":
    app.run(debug=True)
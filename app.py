print("Starting NextGen AI Solutions chatbot server...")

from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

# Predefined question-answer pairs (case-insensitive)
qa_pairs = {
    "hi": "Hello!",
    "hello": "Hi there!",
    "good morning": "Very good morning to you!",
    "how are you": "I'm fine, thank you!",
    "how's the day": "It's wonderful!",
    "what is the full form of rbi": "Reserve Bank of India",
    "java definition": "Java is a high-level, object-oriented programming language.",
    "thank you for the conversation": "You're welcome! Have a great day!"
}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_input = request.json.get("message", "").strip().lower()

    # Try to find a matching reply, default if not found
    response = qa_pairs.get(user_input, "Sorry, I don't understand that. Can you ask something else?")

    return jsonify({"response": response})

if __name__ == "__main__":
    print("Starting NextGen AI Solutions chatbot server...")
    app.run(debug=True)

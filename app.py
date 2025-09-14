import os
import google.generativeai as genai
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

try:
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY not found in .env file")
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("gemini-1.5-flash")
    chat = model.start_chat(history=[])
    print("Gemini model configured successfully.")
except Exception as e:
    print(f"Error congiguration Gemini model :{e}" )
    chat=None    
@app.route('/ask', methods=['POST'])
def ask():
    if chat is None:
        return jsonify({"error": "Chatbot is not initialized."}), 500

    user_message = request.json.get("message")
    if not user_message:
        return jsonify({"error": "No message provided."}), 400

    try:
        print(f"Sending to Gemini: {user_message}")
        response = chat.send_message(user_message)
        print(f"Received from Gemini: {response.text}")
        return jsonify({"response": response.text})
    except Exception as e:
        print(f"Error during chat communication: {e}")
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True,port=5000)

from flask import Flask, render_template, request, jsonify
from negotiator import generate_response
from scraper import fetch_product_details

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def chatbot_response():
    user_input = request.json["message"]
    product_data = fetch_product_details(user_input)
    bot_reply = generate_response(user_input, product_data)
    return jsonify({"response": bot_reply})

if __name__ == "__main__":
    app.run(debug=True)

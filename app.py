from flask import Flask, render_template, request
from chatterbot import ChatBot
from chatterbot.trainers import ChatterBotCorpusTrainer
from datetime import datetime

app = Flask(__name__)

chatbot = ChatBot('SupportBot')
trainer = ChatterBotCorpusTrainer(chatbot)
trainer.train('chatterbot.corpus.english')

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["GET"])
def get_bot_response():
    user_text = request.args.get('msg')
    response_text = str(chatbot.get_response(user_text))
    timestamp = datetime.now().strftime("%H:%M:%S")  # Add timestamp
    return f"{response_text} <span class='timestamp'>{timestamp}</span>"

if __name__ == "__main__":
    app.run(debug=True)
# app.py
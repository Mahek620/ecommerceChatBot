from flask import Flask, render_template, jsonify, request
from dotenv import load_dotenv
import os
from ecommbot.retrieval_generation import generation
from ecommbot.ingest import ingestdata

app = Flask(__name__)

load_dotenv()

vstore = ingestdata("done")
chain = generation(vstore)  # This should now be using Cohere throughout

@app.route("/")
def index():
    return render_template('chat.html')

@app.route("/get", methods=["GET", "POST"])
def chat():
    msg = request.form["msg"]
    input = msg
    result = chain.invoke(input)  # This uses Cohere for the LLM call
    print("Response : ", result)
    return str(result)

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=False)

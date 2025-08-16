from flask import Flask
import os
from dotenv import load_dotenv


from repository.repository import Repository

load_dotenv()
app = Flask(__name__)

conn_string = os.getenv('CONNECTION_STRING')

Repo = Repository(conn_string)

# Repo._insert("Well WEll Well No Message", [12,12],"TEstUser")


@app.route("/")
def home():
    return "Hello, Flask!"

# @app.route("/sendmessages")
# def sendmessages():

@app.route("/fetchMessages")
def fetchMessages():
    return


if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)

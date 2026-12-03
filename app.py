from flask import Flask, escape

app = Flask(__name__)

@app.route("/")
def home():
    return f"<h1>Hello {escape('world')}</h1>"

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)

from flask import Flask, render_template, jsonify

app = Flask(__name__)

@app.get("/")
def home():
    return render_template("index.html")

@app.get("/health")
def health():
    return jsonify(
        status="ok",
        product="AuthorIZE",
        expansion="Author Identity · Zero-loss · Database",
        stage="public-mvp"
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8015, debug=True)

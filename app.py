from flask import Flask, render_template, request, jsonify
import hashlib
from zxcvbn import zxcvbn

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/password-strength", methods=["POST"])
def password_strength():

    data = request.get_json(silent=True) or {}
    password = data.get("password", "")

    if not isinstance(password, str) or not password:
        return jsonify({"error": "Please enter a password"}), 400

    if len(password) > 256:
        return jsonify({"error": "Password is too long"}), 400

    result = zxcvbn(password)

    ratings = {
        0: "Very Weak",
        1: "Weak",
        2: "Fair",
        3: "Strong",
        4: "Very Strong"
    }

    return jsonify({
        "score": result["score"],
        "rating": ratings[result["score"]],
        "suggestions": result["feedback"]["suggestions"],
        "warning": result["feedback"]["warning"]
    })


@app.route("/api/hash", methods=["POST"])
def generate_hash():
    data = request.get_json(silent=True) or {}

    text = data.get("text", "")
    algorithm = data.get("algorithm", "sha256")

    if not isinstance(text, str) or not text:
        return jsonify({"error": "Please enter text to hash"}), 400

    if algorithm not in ["sha256", "sha512", "md5"]:
        return jsonify({"error": "Invalid algorithm"}), 400

    hash_object = hashlib.new(algorithm)
    hash_object.update(text.encode("utf-8"))

    return jsonify({
        "algorithm": algorithm,
        "hash": hash_object.hexdigest()
    })

if __name__ == "__main__":
    app.run(debug=True)

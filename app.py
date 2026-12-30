from flask import Flask, request, render_template_string
import redis
import os
import hashlib
import json
from datetime import datetime

app = Flask(__name__)

# Connect to Redis
redis_client = redis.Redis(
    host=os.getenv("REDIS_HOST", "localhost"),
    port=int(os.getenv("REDIS_PORT", 6379)),
    decode_responses=True
)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Love Calculator</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: #fff0f5;
            text-align: center;
            padding: 50px;
        }
        .container {
            background: white;
            padding: 30px;
            border-radius: 15px;
            max-width: 450px;
            margin: auto;
            box-shadow: 0 4px 12px rgba(0,0,0,0.1);
        }
        input, button {
            padding: 12px;
            margin: 10px;
            width: 80%;
            border-radius: 8px;
            border: 1px solid #ddd;
        }
        button {
            background: #e91e63;
            color: white;
            cursor: pointer;
            border: none;
        }
        .result {
            color: #e91e63;
            font-size: 24px;
            margin-top: 20px;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>❤️ Love Calculator ❤️</h1>
        <p>Discover your compatibility!</p>

        <form method="POST">
            <input type="text" name="name1"
                   placeholder="Your name" required>

            <input type="text" name="name2"
                   placeholder="Partner's name" required>

            <button type="submit">Calculate Love</button>
        </form>

        {% if result is not none %}
            <div class="result">
                {{ name1 }} and {{ name2 }}:
                {{ result }}% ❤️
            </div>
        {% endif %}
    </div>
</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    name1 = ""
    name2 = ""

    if request.method == "POST":
        name1 = request.form["name1"].strip()
        name2 = request.form["name2"].strip()

        if not name1 or not name2:
            return "Please enter both names.", 400

        names = sorted([name1.lower(), name2.lower()])
        combined = "".join(names)

        score_hash = hashlib.sha256(
            combined.encode()
        ).hexdigest()

        result = int(score_hash[:8], 16) % 101

        history = {
            "name1": name1,
            "name2": name2,
            "result": result,
            "date": datetime.now().isoformat()
        }

        redis_client.rpush(
            "love_calculations",
            json.dumps(history)
        )

    return render_template_string(
        HTML,
        result=result,
        name1=name1,
        name2=name2
    )


@app.route("/health")
def health():
    redis_client.ping()
    return {"status": "healthy", "redis": "connected"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
import os
from flask import Flask, request, render_template_string

app = Flask(__name__)

PAGE = """
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>My Cloud App</title>
  <style>
    body { font-family: system-ui, sans-serif; background: #e8f1fb; color: #14233b;
           max-width: 28rem; margin: 4rem auto; padding: 0 1rem; }
    input, button { font: inherit; padding: .6rem; border-radius: 6px; border: 1px solid #567; }
    button { background: #1d4f91; color: white; cursor: pointer; }
  </style>
</head>
<body>
  <h1>Welcome to My Cloud App</h1>
  <form method="post">
    <label for="name">Your name</label><br>
    <input id="name" name="name" required>
    <button>Greet me</button>
  </form>
  {% if name %}<h2>Hello, {{ name }}!</h2>{% endif %}
</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def home():
    name = request.form.get("name", "").strip()
    return render_template_string(PAGE, name=name)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))

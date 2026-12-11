from flask import Flask, request, redirect, render_template_string
import os

app = Flask(__name__)
todos = []

PAGE = """
<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>To-Do List</title></head>
<body style="font-family:sans-serif;max-width:480px;margin:40px auto">
<h2>To-Do List</h2>
<form method="post" action="/add">
  <input name="task" placeholder="New task" required>
  <button>Add</button>
</form>
<ul>
{% for t in todos %}
  <li>{{ t }} <a href="/delete/{{ loop.index0 }}">delete</a></li>
{% endfor %}
</ul>
</body></html>
"""

@app.route("/")
def index():
    return render_template_string(PAGE, todos=todos)

@app.route("/add", methods=["POST"])
def add():
    todos.append(request.form["task"])
    return redirect("/")

@app.route("/delete/<int:i>")
def delete(i):
    if 0 <= i < len(todos):
        todos.pop(i)
    return redirect("/")

@app.route("/health")
def health():
    return "ok"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))

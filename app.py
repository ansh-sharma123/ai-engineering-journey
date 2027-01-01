
from flask import Flask, request, render_template_string

app = Flask(__name__)

html = """
<h2>Multiplication Table</h2>

<form method="POST">
    <input type="number" name="num"
           placeholder="Enter any number" required>
    <button type="submit">Generate Table</button>
</form>

{% if table %}
    <h3>Table of {{ number }}</h3>
    {% for line in table %}
        <p>{{ line }}</p>
    {% endfor %}
{% endif %}
"""

@app.route("/", methods=["GET", "POST"])
def multiplication():
    table = []
    number = ""

    if request.method == "POST":
        number = int(request.form["num"])

        for i in range(1, 11):
            table.append(f"{number} x {i} = {number * i}")

    return render_template_string(
        html, table=table, number=number
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

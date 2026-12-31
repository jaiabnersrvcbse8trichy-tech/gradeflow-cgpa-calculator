import os
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)


def calculate_cgpa(subjects):
    """Calculate credit-weighted CGPA."""
    total_credits = 0
    weighted_points = 0

    for subject in subjects:
        name = str(subject.get("name", "")).strip()
        credits = subject.get("credits")
        grade_point = subject.get("grade_point")

        if not name:
            raise ValueError("Every subject needs a name.")

        try:
            credits = float(credits)
            grade_point = float(grade_point)
        except (TypeError, ValueError):
            raise ValueError(f"Enter valid numbers for {name}.")

        if credits <= 0:
            raise ValueError(f"Credits for {name} must be greater than zero.")
        if not 0 <= grade_point <= 10:
            raise ValueError(f"Grade point for {name} must be between 0 and 10.")

        total_credits += credits
        weighted_points += credits * grade_point

    if total_credits == 0:
        raise ValueError("Add at least one subject.")

    return weighted_points / total_credits, total_credits


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/calculate", methods=["POST"])
def calculate():
    data = request.get_json(silent=True) or {}
    subjects = data.get("subjects", [])

    try:
        cgpa, total_credits = calculate_cgpa(subjects)
        return jsonify({
            "cgpa": round(cgpa, 2),
            "total_credits": total_credits,
            "subject_count": len(subjects)
        })
    except ValueError as error:
        return jsonify({"error": str(error)}), 400


if __name__ == "__main__":
    # Local development only. Render uses Gunicorn in production.
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)

# Gradeflow — CGPA Calculator

A mobile-friendly, credit-weighted CGPA calculator.

## Public website

The static website is in `docs/index.html` and can be published with GitHub Pages. It calculates in the visitor's browser, so users do not need an account and their subject inputs are not sent to a server.

Once GitHub Pages is enabled, the public address will be:
`https://<github-username>.github.io/gradeflow-cgpa-calculator/`

## Run the Flask version locally

1. Open this folder in VS Code.
2. Install dependencies:
   `python -m pip install -r requirements.txt`
3. Run:
   `python app.py`
4. Open http://127.0.0.1:5000

## Calculation

CGPA = sum(Credits × Grade Points) / sum(Credits)

Grade points are validated on a 0–10 scale and credits must be greater than zero.

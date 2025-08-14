from flask import Flask, render_template
from scraper import get_all_articles  # ✅ This line imports from scraper.py

app = Flask(__name__)

@app.route("/")
def home():
    articles = get_all_articles()  # ✅ This calls the function from scraper.py
    return render_template("home.html", articles=articles)

if __name__ == "__main__":
    app.run(debug=True)

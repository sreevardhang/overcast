# AI assistance: project structure and guidance from Claude (Anthropic).
import requests
from flask import Flask, render_template, request

from weather import search_locations

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/search")
def search_loc():
    query = request.args.get("q", "").strip()
    if not query:
        return render_template(
            "index.html",
            error="Please enter a location to search for.",
            query=query,
        )

    try:
        matches = search_locations(query)
    except requests.RequestException:
        return render_template(
            "index.html",
            error="Could not reach the weather service. Please try again.",
            query=query,
        )

    if not matches:
        return render_template(
            "index.html",
            error="Place not found. Try a different location.",
            query=query,
        )

    return render_template("matches.html", matches=matches, query=query)
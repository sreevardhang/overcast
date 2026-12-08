# AI assistance: project structure and guidance from Claude (Anthropic).
import math

import requests
from flask import Flask, render_template, request

from weather import (
    build_daily,
    format_date,
    format_time,
    get_forecast,
    get_weather_code,
    search_locations,
)

app = Flask(__name__)


def show_error(message, query=""):
    return render_template("index.html", error=message, query=query)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/search")
def search_loc():
    query = request.args.get("q", "").strip()
    if not query:
        return show_error("Please enter a location to search for.", query)

    try:
        matches = search_locations(query)
    except requests.RequestException:
        return show_error(
            "Could not reach the weather service. Please try again.",
            query,
        )

    if not matches:
        return show_error("Place not found. Try a different location.", query)

    return render_template("matches.html", matches=matches, query=query)


@app.route("/forecast")
def forecast():
    try:
        latitude = float(request.args.get("lat"))
        longitude = float(request.args.get("lon"))
    except (TypeError, ValueError):
        return show_error("Please choose a valid location to view its forecast.")

    if (
        not math.isfinite(latitude)
        or not math.isfinite(longitude)
        or not -90 <= latitude <= 90
        or not -180 <= longitude <= 180
    ):
        return show_error("Please choose a valid location to view its forecast.")

    place_name = request.args.get("name", "").strip() or "Selected location"

    try:
        weather = get_forecast(latitude, longitude)
    except requests.RequestException:
        return show_error("Could not reach the weather service. Please try again.")

    return render_template(
        "dashboard.html",
        place_name=place_name,
        current=weather["current"],
        current_date=format_date(weather["current"]["time"]),
        current_time=format_time(weather["current"]["time"]),
        current_description=get_weather_code(weather["current"]["weather_code"]),
        current_units=weather["current_units"],
        daily_units=weather["daily_units"],
        daily=build_daily(weather),
    )
# AI assistance: project structure and guidance from Claude (Anthropic).
import math

import requests
from flask import Flask, render_template, request

from weather import (
    build_daily,
    build_hourly,
    format_date,
    format_time,
    get_forecast,
    get_weather_code,
    search_locations,
)

app = Flask(__name__)


def requested_units():
    units = request.args.get("units", "metric")
    return units if units in {"metric", "imperial"} else "metric"


def show_error(message, query="", units="metric", status=200):
    return (
        render_template("index.html", error=message, query=query, units=units),
        status,
    )


@app.route("/")
def index():
    return render_template("index.html", units=requested_units())


@app.route("/search")
def search_loc():
    query = request.args.get("q", "").strip()
    units = requested_units()
    if not query:
        return show_error("Please enter a location to search for.", query, units, 400)

    try:
        matches = search_locations(query)
    except requests.RequestException:
        return show_error(
            "Could not reach the weather service. Please try again.",
            query,
            units,
            502,
        )

    if not matches:
        return show_error(
            "Place not found. Try a different location.", query, units, 404
        )

    return render_template("matches.html", matches=matches, query=query, units=units)


@app.route("/forecast")
def forecast():
    try:
        latitude = float(request.args.get("lat"))
        longitude = float(request.args.get("lon"))
    except (TypeError, ValueError):
        return show_error(
            "Please choose a valid location to view its forecast.",
            units=requested_units(),
            status=400,
        )

    if (
        not math.isfinite(latitude)
        or not math.isfinite(longitude)
        or not -90 <= latitude <= 90
        or not -180 <= longitude <= 180
    ):
        return show_error(
            "Please choose a valid location to view its forecast.",
            units=requested_units(),
            status=400,
        )

    place_name = request.args.get("name", "").strip() or "Selected location"
    units = requested_units()

    try:
        weather = get_forecast(latitude, longitude, units=units)
    except requests.RequestException:
        return show_error(
            "Could not reach the weather service. Please try again.",
            units=units,
            status=502,
        )

    daily = build_daily(weather)
    return render_template(
        "dashboard.html",
        place_name=place_name,
        lat=latitude,
        lon=longitude,
        units=units,
        other_units="imperial" if units == "metric" else "metric",
        current=weather["current"],
        current_date=format_date(weather["current"]["time"]),
        current_time=format_time(weather["current"]["time"]),
        current_description=get_weather_code(weather["current"]["weather_code"]),
        current_units=weather["current_units"],
        daily_units=weather["daily_units"],
        daily=daily,
        chart_data={
            "hourly": build_hourly(weather),
            "daily": {
                "labels": [day["date"] for day in daily],
                "highs": [day["high"] for day in daily],
                "lows": [day["low"] for day in daily],
            },
            "units": weather["hourly_units"],
        },
    )
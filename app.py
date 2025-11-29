from flask import Flask, request, render_template_string
import requests, os

app = Flask(__name__)
API_KEY = os.environ.get("OPENWEATHER_API_KEY", "")

HTML = """
<!doctype html>
<title>Weather</title>
<h1>Weather Forecast</h1>
<form method="get">
  <input name="city" placeholder="Enter city" value="{{city or ''}}" />
  <button type="submit">Get</button>
</form>
{% if weather %}
  <h2>{{ weather['name'] }}</h2>
  <p>Temp: {{ weather['main']['temp'] }}°C</p>
  <p>{{ weather['weather'][0]['description'] }}</p>
{% elif error %}
  <p style="color:red">{{ error }}</p>
{% endif %}
"""

@app.route("/", methods=["GET"])
def home():
    city = request.args.get("city", "Chandigarh")
    if not API_KEY:
        return render_template_string(HTML, city=city, error="API key missing"), 500

    try:
        r = requests.get(
            "https://api.openweathermap.org/data/2.5/weather",
            params={"q": city, "appid": API_KEY, "units": "metric"},
            timeout=5
        )
        if r.status_code != 200:
            return render_template_string(HTML, city=city, error=r.text), 500
        return render_template_string(HTML, city=city, weather=r.json())
    except Exception as e:
        return render_template_string(HTML, city=city, error=str(e)), 500

if __name__ == "__main__":
    app.run()

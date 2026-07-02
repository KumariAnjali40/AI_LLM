import requests


def get_weather(city):
    url = f"https://wttr.in/{city}?format=%C+%t"

    try:
        response = requests.get(url, timeout=10)

        if response.status_code == 200:
            return response.text

        return "Unable to fetch weather"

    except Exception as e:
        return str(e)
# Weather Me

A lightweight weather application built with **Django**, **HTMX**, and **TailwindCSS**.  
It provides real-time weather data for any city using the **OpenWeatherMap API**.

This project demonstrates how to integrate an external REST API into a Django web application with a responsive, modern UI and minimal JavaScript through HTMX.

---

## Features

- Real-time weather updates from OpenWeatherMap  
- Search by city name  
- Responsive interface built with TailwindCSS  
- Dynamic weather icons and live weather descriptions  
- Minimal page reloads using HTMX  
- Clean, modular Django app structure  

---

## Screenshots

**Montego Bay, Jamaica**  
![App Screenshot](base/assets/sc1.png)

**Sandusky, Ohio, USA**  
![App Screenshot](base/assets/sc2.png)

---

## Project Structure

```
weather_app/
├── base/
│   ├── assets/
│   ├── migrations/
│   ├── static/base/
│   ├── templates/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── django_weather_app/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── db.sqlite3
├── manage.py
├── package.json
├── package-lock.json
├── .gitignore
└── README.md
```

---

## How It Works

Weather data is fetched from the [OpenWeatherMap API](https://openweathermap.org/api) using Python’s `requests` library.  
When a user enters a city name, the application requests the live weather data, processes it, and displays it using the Django templating engine.

### Example: `views.py`
```python
import requests
from django.shortcuts import render

def get_weather(city):
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": "YOUR_API_KEY",
        "units": "metric"
    }
    response = requests.get(url, params=params)
    if response.status_code != 200:
        return None
    return response.json()

def home(request):
    city = request.GET.get('city', 'London')
    data = get_weather(city)
    if data:
        context = {
            "city": data["name"],
            "country": data["sys"]["country"],
            "temperature": round(data["main"]["temp"], 1),
            "feels_like": data["main"]["feels_like"],
            "humidity": data["main"]["humidity"],
            "wind_speed": data["wind"]["speed"],
            "weather": data["weather"][0]["main"],
            "description": data["weather"][0]["description"],
            "icon": data["weather"][0]["icon"],
        }
        return render(request, "index.html", context)
    return render(request, "index.html")
```

---

## Technologies

| Component | Technology |
|------------|-------------|
| Backend | Django |
| Frontend | HTMX, TailwindCSS |
| API | OpenWeatherMap |
| Template Engine | Django Templates |
| Database | SQLite (default) |
| Icons | Ionicons |

---

## Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/weather_app.git
   cd weather_app
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # macOS/Linux
   venv\Scripts\activate     # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Add your API key**
   Open `base/views.py` and replace:
   ```python
   api_key = "YOUR_API_KEY"
   ```
   with your own key from [OpenWeatherMap](https://openweathermap.org/api).

5. **Run database migrations**
   ```bash
   python manage.py migrate
   ```

6. **Start the development server**
   ```bash
   python manage.py runserver
   ```

7. **Open the app in your browser**
   ```
   http://127.0.0.1:8000/
   ```

---

## Usage

Enter any city name in the search bar, and the app will display:

- Current temperature (°C)
- Weather condition and description
- Wind speed
- Humidity
- Feels-like temperature
- Weather icon

The data updates dynamically without reloading the page, powered by HTMX.

---

## Customization

- **Styling**: Edit TailwindCSS styles in  
  `base/static/base/src/output.css`

- **Templates**: Modify the UI in  
  `base/templates/index.html`

- **Backend Logic**: Update API handling and context in  
  `base/views.py`

---
## Author

Calvin


Built with Django, styled with TailwindCSS, and powered by live weather data.

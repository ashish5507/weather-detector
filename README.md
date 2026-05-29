# Weather Detector

A lightweight Django web application that fetches real-time weather data for any city in the world using the OpenWeatherMap API.

---

## Features

- Search weather by city name
- Displays temperature, humidity, pressure, and weather description
- Handles invalid city names gracefully
- Environment-based API key management for security
- Responsive UI built with Bootstrap 3

---

## Tech Stack

- **Backend** — Python 3.12, Django 6
- **Frontend** — HTML, Bootstrap 3
- **API** — OpenWeatherMap (Geocoding + Current Weather)

---

## Getting Started

### Prerequisites

- Python 3.10 or higher
- An OpenWeatherMap API key — get one free at [openweathermap.org](https://openweathermap.org/api)

### Installation

**1. Clone the repository**
```bash
git clone https://github.com/ashish5507/weather-detector.git
cd weather-detector
```

**2. Create and activate a virtual environment**
```bash
python -m venv venv
source venv/bin/activate        # On Windows: venv\Scripts\activate
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Set up environment variables**

Create a `.env` file in the project root (next to `manage.py`):
```
API_KEY=your_openweathermap_api_key_here
```

**5. Apply migrations**
```bash
python manage.py migrate
```

**6. Run the development server**
```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000` in your browser.

---

## Project Structure

```
weather-detector/
├── manage.py
├── requirements.txt
├── .env                  # Not committed — contains secret API key
├── .env.example          # Committed — template for others
├── .gitignore
├── templates/
│   └── index.html
├── weatherapp/
│   ├── views.py
│   ├── urls.py
│   └── models.py
└── weatherproject/
    ├── settings.py
    └── urls.py
```

---

## Environment Variables

| Variable  | Description                        |
|-----------|------------------------------------|
| `API_KEY` | Your OpenWeatherMap API key        |

Copy `.env.example` to `.env` and fill in your own values.

---

## API Reference

This project uses two OpenWeatherMap endpoints:

- **Geocoding API** — converts city name to coordinates
  `http://api.openweathermap.org/geo/1.0/direct?q={city}&appid={key}`

- **Current Weather API** — fetches weather data by coordinates
  `https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={key}`

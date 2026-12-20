# DSV-PYTHON

Interactive Dash and Plotly web application for exploring Airbnb listings in Monterrey (`untitled0.py`).

## Features

- Loads Monterrey Airbnb listings data (`latitude`, `longitude`, `price`, `minimum_nights`, `neighbourhood`).
- Filter listings by **Neighbourhood** dropdown (`All Neighbourhoods` or a specific neighbourhood).
- Filter listings by **Maximum Price per Night ($)** slider.
- Displays an interactive scatter map colored by listing price.

## Setup & Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Run locally (listens on `0.0.0.0:8052`):

```bash
python untitled0.py
```

Or serve with Gunicorn:

```bash
gunicorn untitled0:server
```
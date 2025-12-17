# Fuel Route Optimization API

## Stack
- Django 5
- Django REST Framework
- OpenRouteService API

## Features
- Route calculation (USA)
- Fuel cost estimation
- Max range: 500 miles
- Mileage: 10 mpg
- Minimal external API calls

## Run
pip install -r requirements.txt  
python manage.py migrate  
python manage.py runserver  

## API
POST /api/route/

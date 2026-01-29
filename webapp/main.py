import os
import base64
from typing import Union
from os.path import dirname, abspath, join
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

current_dir = dirname(abspath(__file__))
static_path = join(current_dir, "static")

app = FastAPI()
app.mount("/ui", StaticFiles(directory=static_path), name="ui")


class Body(BaseModel):
    length: Union[int, None] = 20


@app.get('/')
def root():
    html_path = join(static_path, "index.html")
    return FileResponse(html_path)


@app.post('/generate')
def generate(body: Body):
    """
    Generate a pseudo-random token ID of twenty characters by default.
    Example POST request body:

    {
        "length": 20
    }
    """
    string = base64.b64encode(os.urandom(64))[:body.length].decode(
        'utf-8')
    return {'token': string}


@app.get('/cities/{country}')
def get_cities(country: str):
    """
    Get a list of cities for a given country/region.
    """
    cities_data = {
        'usa': ['New York', 'Los Angeles', 'Chicago', 'Houston',
                'Phoenix'],
        'canada': ['Toronto', 'Vancouver', 'Montreal', 'Calgary',
                   'Ottawa'],
        'uk': ['London', 'Manchester', 'Birmingham', 'Leeds',
               'Glasgow'],
        'france': ['Paris', 'Marseille', 'Lyon', 'Toulouse', 'Nice'],
        'japan': ['Tokyo', 'Osaka', 'Yokohama', 'Nagoya', 'Sapporo'],
        'spain': ['Madrid', 'Barcelona', 'Valencia', 'Seville', 'Bilbao']
    }

    country_lower = country.lower()
    if country_lower in cities_data:
        return {'country': country,
                'cities': cities_data[country_lower]}
    else:
        return {'country': country, 'cities': [],
                'message': 'Country not found'}
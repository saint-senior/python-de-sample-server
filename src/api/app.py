"""The API entry point for the Flask API.

The API server is started by running this file directly
from Python. The API is specified in the OpenAPI file
swagger.yml in this directory. The routes are defined by
the Connexion library in routes.py.

Run:
    python src/api/app.py
from the root directory.

Then navigate to localhost:8000/api/ui to see the API documentation,
or navigate to localhost:8000/api/<route> to see an API request result.
"""
import logging
from dotenv import load_dotenv
from fastapi import FastAPI


logging.basicConfig(level=logging.DEBUG)

load_dotenv()

PORT = 8000

app = FastAPI()


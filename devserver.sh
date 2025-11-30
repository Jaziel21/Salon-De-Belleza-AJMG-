#!/bin/sh
source .venv/bin/activate
python backend_SalonDeBelleza/manage.py runserver $PORT

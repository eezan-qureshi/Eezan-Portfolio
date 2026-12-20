# Eezan Ahmed Qureshi - Portfolio
Portfolio website built with FastApi (Backend) and HTML/CSS/JS (frontend).

## Run locally  with Docker
docker build -t eezan-portfolio .
docker run -d -p 8000:8000 eezan-portfolio

Open http://localhost:8000

## Run without Docker
pip install -r requirements.txt
uvicorn main:app --reload

## Files
- main.py: FASTAPI backend
- static/index.html: frontend
- Dockerfile: container configuration
- requirements.txt: Python Dependencies

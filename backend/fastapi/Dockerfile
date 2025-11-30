FROM python:3.10-slim
WORKDIR /app
COPY requirements.txt /app/
RUN apt-get update && apt-get install -y build-essential && pip install --no-cache-dir -r requirements.txt
COPY app.py /app/
EXPOSE 8000
CMD [ "uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000" ]

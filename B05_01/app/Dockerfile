FROM python:3.11-slim

WORKDIR /app

COPY main.py .

RUN pip install mysql-connector-python

CMD ["python", "main.py"]

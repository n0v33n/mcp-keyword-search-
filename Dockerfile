FROM python:3.10-slim

WORKDIR /app

# Install Git first (required for pip to fetch from GitHub)
RUN apt-get update && apt-get install -y git

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 7860
CMD ["python", "server.py"]

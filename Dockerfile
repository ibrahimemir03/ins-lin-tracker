# Python image
FROM python:3.11-slim

# Çalışma dizini
WORKDIR /app

# Gereksinimler
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Proje dosyaları
COPY . .

# Port
EXPOSE 5001

# Uygulamayı çalıştır
CMD ["python", "app.py"]

# 1. Python imajı
FROM python:3.9-slim

# 2. Çalışma dizini
WORKDIR /app

# 3. Bağımlılıkları yükle
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Tüm dosyaları kopyala
COPY . .

# 5. Portu aç
EXPOSE 8000

# 6. ÇÖZÜM: Python modülü olarak uvicorn'u başlat (Hatanı bu satır çözer)
CMD ["python", "-m", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
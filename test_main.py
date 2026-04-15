from fastapi.testclient import TestClient
from main import app # Kendi yazdığın main.py'den app'i çağırıyoruz
import pytest
client = TestClient(app)

# TEST 1: Sağlık kontrolü çalışıyor mu?
def test_read_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "up"}

# TEST 2: Geçersiz sıcaklık (100 derece) gönderince Pydantic hata veriyor mu?
def test_invalid_temperature():
    payload = {
        "timestamp": "2026-04-15T22:00:00",
        "temperature": 100, # Limitimiz 60'tı!
        "is_holiday": False,
        "region_id": 1
    }
    response = client.post("/predict", json=payload)
    assert response.status_code == 422 # 422 "Unprocessable Entity" bekliyoruz
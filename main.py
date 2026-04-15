from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from loguru import logger
import datetime
import sys

# 1. LOGURU YAPILANDIRMASI (İlandaki Logging Maddesi)
logger.remove()
logger.add(sys.stdout, format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level:11}</level> | {message}",
           level="INFO")
logger.add("app_logs.log", rotation="500 MB")  # Logları dosyaya da kaydeder

app = FastAPI(title="Wattica ML Service")


# 2. VERİ DOĞRULAMA (İlandaki Pydantic Maddesi)
class PredictionInput(BaseModel):
    timestamp: datetime.datetime
    temperature: float = Field(..., ge=-50, le=60)  # -50 ile 60 derece arası zorunlu
    is_holiday: bool
    region_id: int = Field(..., gt=0)  # Sadece pozitif ID'ler


# 3. BACKEND SERVİSİ VE EXCEPTION HANDLING
@app.post("/predict")
async def predict_consumption(data: PredictionInput):
    logger.info(f"İstek alındı: Bölge {data.region_id}, Sıcaklık {data.temperature}")

    try:
        # Burada senin modelin çalışıyor gibi simüle ediyoruz
        # prediction = model.predict([data.temperature])
        prediction_result = 450.75

        logger.success(f"Tahmin başarılı: {prediction_result}")
        return {"status": "success", "data": {"mwh": prediction_result}}

    except Exception as e:
        # Beklenmedik hataları yakalar ve loglar
        logger.error(f"Tahmin sırasında hata: {str(e)}")
        raise HTTPException(status_code=500, detail="Model sunucu hatası")


@app.get("/health")
def health():
    return {"status": "up"}
from pydantic import BaseModel, Field, field_validator
from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from typing import Optional
import pandas as pd
import joblib
import logging

# -----------------------------------------------------------------------------
# 🧩 App Setup
# -----------------------------------------------------------------------------
app = FastAPI(
    title="📱 Cellphone Price Range Prediction API",
    description="Predict cellphone price range (Low / Medium / High / Very High) from specifications",
    version="1.1.0"
)

# -----------------------------------------------------------------------------
# 🧠 Logging Configuration
# -----------------------------------------------------------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] - %(message)s"
)
logger = logging.getLogger(__name__)

# -----------------------------------------------------------------------------
# 📦 Model Loading
# -----------------------------------------------------------------------------
try:
    model = joblib.load("cellphone_model.pkl")
    logger.info("✅ Model pipeline loaded successfully!")
except Exception as e:
    logger.error(f"❌ Failed to load model: {e}")
    raise RuntimeError("Model could not be loaded. Please check the file path or environment setup.")

# -----------------------------------------------------------------------------
# 📋 Pydantic Input Schema
# -----------------------------------------------------------------------------
class PydanticInput(BaseModel):
    battery_power: int = Field(..., ge=500, description="Battery power in mAh")
    blue: str = Field(..., description="Bluetooth availability ('Has' or 'not')")
    clock_speed: float = Field(..., ge=0.5, description="Clock speed in GHz")
    dual_sim: str = Field(..., description="Dual SIM availability ('Has' or 'not')")
    fc: int = Field(..., ge=0, le=20, description="Front camera megapixels")
    four_g: str = Field(..., description="4G availability ('Has' or 'not')")
    int_memory: int = Field(..., ge=0, le=64, description="Internal memory in GB")
    m_dep: float = Field(..., ge=0.1, le=1, description="Mobile depth in cm")
    mobile_wt: int = Field(..., ge=60, le=210, description="Mobile weight in grams")
    n_cores: int = Field(..., ge=1, le=8, description="Number of cores")
    pc: int = Field(..., ge=0, le=50, description="Primary camera megapixels")
    px_height: int = Field(..., ge=225, le=2000, description="Pixel height of the display")
    px_width: int = Field(..., ge=500, le=2000, description="Pixel width of the display")
    ram: int = Field(..., ge=250, le=4000, description="RAM in MB")
    sc_h: int = Field(..., ge=5, le=20, description="Screen height in cm")
    sc_w: int = Field(..., ge=4, le=20, description="Screen width in cm")
    talk_time: int = Field(..., ge=2, le=20, description="Talk time in hours")
    three_g: str = Field(..., description="3G availability ('Has' or 'not')")
    touch_screen: str = Field(..., description="Touch screen availability ('Has' or 'not')")
    wifi: str = Field(..., description="WiFi availability ('Has' or 'not')")

    @field_validator('blue', 'dual_sim', 'four_g', 'three_g', 'touch_screen', 'wifi')
    @classmethod
    def validate_availability(cls, v: str) -> int:
        v = v.strip().lower()
        if v in ['has', 'yes', '1', 'true','Has']:
            return 1
        elif v in ['not', 'no', '0', 'false','Not']:
            return 0
        raise ValueError("Value must be either 'Has' or 'not'")

# -----------------------------------------------------------------------------
# 🏠 Home Endpoint
# -----------------------------------------------------------------------------
@app.get("/")
def home():
    return {
        "message": "📱 Welcome to the Cellphone Price Range Prediction API!",
        "usage": "Send a POST request to /predict with cellphone specs to get price range."
    }

# -----------------------------------------------------------------------------
# 🤖 Prediction Endpoint
# -----------------------------------------------------------------------------
@app.post("/predict")
def predict_price_range(input_data: PydanticInput):
    """
    Predicts cellphone price range given its technical specifications.
    """
    try:
        # Convert validated input to DataFrame
        input_df = pd.DataFrame([input_data.model_dump()])

        # Make prediction
        prediction = model.predict(input_df)

        # Map numeric prediction to label
        price_range_mapping = {
            0: "Low Cost",
            1: "Medium Cost",
            2: "High Cost",
            3: "Very High Cost"
        }

        predicted_label = price_range_mapping.get(int(prediction[0]), "Unknown")
        logger.info(f"Prediction successful: {predicted_label}")

        return JSONResponse(
            content={
                "predicted_price_range": predicted_label,
                "details": input_df.to_dict(orient="records")[0]
            },
            status_code=200
        )

    except Exception as e:
        logger.error(f"Prediction failed: {e}")
        raise HTTPException(status_code=500, detail=f"Prediction failed: {str(e)}")

# -----------------------------------------------------------------------------
# Run with: uvicorn app:app --reload
# -----------------------------------------------------------------------------

from pydantic import BaseModel, Field


class FirePredictionRequest(BaseModel):
    temp_mean_c: float = Field(..., description="Mean daily temperature in Celsius")
    temp_max_c: float = Field(..., description="Maximum daily temperature in Celsius")
    temp_min_c: float = Field(..., description="Minimum daily temperature in Celsius")
    dewpoint_mean_c: float = Field(..., description="Mean dewpoint in Celsius")
    wind_speed_mean_ms: float = Field(..., ge=0, description="Mean wind speed in m/s")
    wind_speed_max_ms: float = Field(..., ge=0, description="Maximum wind speed in m/s")
    soil_moisture_mean: float = Field(..., ge=0, description="Mean volumetric soil moisture")
    precip_mm: float = Field(..., ge=0, description="Daily precipitation in mm")
    solar_radiation_mj_m2: float = Field(..., ge=0, description="Solar radiation in MJ/m2")

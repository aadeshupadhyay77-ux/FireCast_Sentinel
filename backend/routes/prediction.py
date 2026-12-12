from fastapi import APIRouter, Depends, HTTPException

from backend.schemas.prediction import FirePredictionRequest
from backend.services.prediction_service import predict_fire_risk
from backend.routes.auth import get_current_user

router = APIRouter(prefix="/api", tags=["Fire Prediction"])


@router.post("/predict")
def predict(
    request: FirePredictionRequest,
    user: dict = Depends(get_current_user),
):
    try:
        result = predict_fire_risk(request.model_dump())
        return {"success": True, "prediction": result}

    except FileNotFoundError as error:
        raise HTTPException(status_code=503, detail=str(error))

    except ValueError as error:
        raise HTTPException(status_code=422, detail=str(error))

from fastapi import FastAPI
from fastapi.responses import JSONResponse
from schema.user_input import UserInput
from model.predict import predict_output, model, MODEL_VERSION
from schema.prediction_response import PredictedResponse
app = FastAPI()

@app.get("/")
def home():
    return {"message": "Insurance Premium Prediction System Running fine."}

@app.get("/health")
def health_check():
    return {
        "status": "OK",
        "version": MODEL_VERSION,
        "model_loaded": model is not None
    }

@app.post("/predict", response_model=PredictedResponse)
def predict_premium(data: UserInput):
    user_input = data.model_dump()
    try:
        prediction = predict_output(user_input)
        return JSONResponse(status_code=200, content=prediction)
    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})

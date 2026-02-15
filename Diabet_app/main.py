from fastapi import FastAPI
from pydantic import BaseModel
from joblib import load
import joblib
import uvicorn
from Diabet_app.api import predict



Diabet_app = FastAPI()
Diabet_app.include_router(predict.diabetes_predict)


if __name__ == '__main__':
    uvicorn.run(Diabet_app, host='127.0.0.1', port=8001)

from fastapi import FastAPI
from PydanticModel.user_input import UserInput
from model.prediction import MODEL_VERSION,predict_output,model
from fastapi.responses import JSONResponse
from PydanticModel.prediction_response import PredictionResponse

app = FastAPI()

@app.get('/')
def home():
    return {'message':'Premium Prediction API'}

@app.get('/check')
def check_health():
    return { 
        'status':'OK',
        'version': MODEL_VERSION,
        'model_loaded' : model is not None
    }
@app.post('/predict',response_model=PredictionResponse)
def predict_premium(data:UserInput):
    user_input = {
        'bmi': data.bmi,
        'age_group': data.age_group,
        'lifestyle_risk': data.lifestyle_risk,
        'city_tier': data.city_tier,
        'income_lpa': data.income_lpa,
        'occupation': data.occupation
    }
    try:
        prediction = predict_output(user_input)
        return JSONResponse(status_code=200,content={'Prediction_Category':prediction})
        
    except Exception as e:
        return JSONResponse(status_code=500,content=str(e))




from fastapi import FastAPI
from user.router import router as user_router
from prediction.router import router as prediction_router
# router 같은 이름 중복으로 추돌을 방지해주기 위해서 별칭 부여 

app = FastAPI()
app.include_router(user_router)
app.include_router(prediction_router)
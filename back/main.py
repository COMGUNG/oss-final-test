from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from models import RecommendationRequest, RecommendationResponse
from recommender import create_recommendation


app = FastAPI(
    title="오늘의 운동 추천 API",
    description="사용자의 목표, 환경, 컨디션을 반영해 오늘의 운동 세션을 추천합니다.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok", "service": "workout-recommendation-api"}


@app.post("/recommend", response_model=RecommendationResponse)
def recommend(request: RecommendationRequest) -> RecommendationResponse:
    return create_recommendation(request)

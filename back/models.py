from typing import Literal

from pydantic import BaseModel, Field


Goal = Literal["체중 감량", "근력 향상"]
Location = Literal["집", "헬스장"]
Focus = Literal["가슴/삼두", "등/이두", "어깨", "하체"]


class RecommendationRequest(BaseModel):
    goal: Goal
    location: Location
    focus: Focus
    wrist_discomfort: bool


class Exercise(BaseModel):
    name: str
    equipment_type: Literal["머신", "비머신"]
    sets: int = Field(ge=1, le=6)
    set_unit: Literal["라운드", "세트"]
    reps: str
    rest_seconds: int = Field(ge=0, le=180)
    tip: str


class RecommendationResponse(BaseModel):
    session_name: str
    reason: str
    method: str
    load_guide: str
    intensity: str
    exercises: list[Exercise]

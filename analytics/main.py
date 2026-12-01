from fastapi import FastAPI
from pydantic import BaseModel, Field

from reporting import summarize

app = FastAPI(title="CampusOS Analytics", version="1.0.0")


class Student(BaseModel):
    department: str | None = None
    semester: str | None = None


class Course(BaseModel):
    id: str


class FeeRecord(BaseModel):
    total: float = Field(ge=0)
    paid: float = Field(ge=0)


class AttendanceRecord(BaseModel):
    total: float = Field(ge=0)
    present: float = Field(ge=0)


class AnalyticsInput(BaseModel):
    students: list[Student] = Field(default_factory=list)
    courses: list[Course] = Field(default_factory=list)
    fees: list[FeeRecord] = Field(default_factory=list)
    attendance: list[AttendanceRecord] = Field(default_factory=list)


@app.get("/health")
def health():
    return {"ok": True}


@app.post("/analytics")
def analytics(payload: AnalyticsInput):
    return summarize(payload.model_dump())

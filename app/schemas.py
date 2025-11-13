from pydantic import BaseModel

class SubmissionCreate(BaseModel):
    code: str
    language: str = "python"

class SubmissionResponse(BaseModel):
    id: int
    status: str
    output: str | None = None

    class Config:
        from_attributes = True
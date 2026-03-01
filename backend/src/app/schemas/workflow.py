from pydantic import BaseModel, Field


class WorkflowRunRequest(BaseModel):
    name: str = Field(min_length=1, max_length=120)
    payload: dict = Field(default_factory=dict)


class WorkflowRunResponse(BaseModel):
    id: int
    name: str
    status: str
    output: dict

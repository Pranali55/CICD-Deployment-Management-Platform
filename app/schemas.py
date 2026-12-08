from datetime import datetime
from pydantic import BaseModel, Field, ConfigDict, HttpUrl
from app.models import RunStatus

class ProjectCreate(BaseModel):
    name: str = Field(min_length=2, max_length=120)
    repository_url: str = Field(min_length=8, max_length=500)
    default_branch: str = Field(default="main", max_length=120)
    environment: str = Field(default="development", max_length=40)
    description: str | None = None

class ProjectOut(ProjectCreate):
    id: int
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)

class RunCreate(BaseModel):
    branch: str = Field(default="main", min_length=1, max_length=120)
    commit_sha: str = Field(default="local-demo", min_length=1, max_length=80)
    environment: str = Field(default="development", max_length=40)
    triggered_by: str = Field(default="manual", max_length=120)

class RunOut(BaseModel):
    id: int
    project_id: int
    commit_sha: str
    branch: str
    environment: str
    status: RunStatus
    triggered_by: str
    started_at: datetime
    finished_at: datetime | None
    model_config = ConfigDict(from_attributes=True)

class LogOut(BaseModel):
    id: int
    run_id: int
    level: str
    message: str
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)

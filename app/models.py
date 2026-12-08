from datetime import datetime
from sqlalchemy import String, Integer, DateTime, ForeignKey, Text, Enum
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base
import enum

class RunStatus(str, enum.Enum):
    queued = "queued"
    running = "running"
    succeeded = "succeeded"
    failed = "failed"
    cancelled = "cancelled"

class Project(Base):
    __tablename__ = "projects"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120), index=True)
    repository_url: Mapped[str] = mapped_column(String(500))
    default_branch: Mapped[str] = mapped_column(String(120), default="main")
    environment: Mapped[str] = mapped_column(String(40), default="development")
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    runs: Mapped[list["DeploymentRun"]] = relationship(back_populates="project", cascade="all, delete-orphan")

class DeploymentRun(Base):
    __tablename__ = "deployment_runs"
    id: Mapped[int] = mapped_column(primary_key=True)
    project_id: Mapped[int] = mapped_column(ForeignKey("projects.id"))
    commit_sha: Mapped[str] = mapped_column(String(80), default="local-demo")
    branch: Mapped[str] = mapped_column(String(120), default="main")
    environment: Mapped[str] = mapped_column(String(40), default="development")
    status: Mapped[RunStatus] = mapped_column(Enum(RunStatus), default=RunStatus.queued)
    triggered_by: Mapped[str] = mapped_column(String(120), default="manual")
    started_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    finished_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
    logs: Mapped[list["RunLog"]] = relationship(back_populates="run", cascade="all, delete-orphan")
    project: Mapped["Project"] = relationship(back_populates="runs")

class RunLog(Base):
    __tablename__ = "run_logs"
    id: Mapped[int] = mapped_column(primary_key=True)
    run_id: Mapped[int] = mapped_column(ForeignKey("deployment_runs.id"))
    level: Mapped[str] = mapped_column(String(20), default="INFO")
    message: Mapped[str] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    run: Mapped["DeploymentRun"] = relationship(back_populates="logs")

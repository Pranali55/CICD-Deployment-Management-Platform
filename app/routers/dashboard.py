from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.database import get_db
from app.models import Project, DeploymentRun, RunStatus

router = APIRouter(prefix="/api/dashboard", tags=["Dashboard"])

@router.get("/summary")
def dashboard_summary(db: Session = Depends(get_db)):
    total_projects = db.query(func.count(Project.id)).scalar() or 0
    total_runs = db.query(func.count(DeploymentRun.id)).scalar() or 0
    succeeded = db.query(func.count(DeploymentRun.id)).filter(DeploymentRun.status == RunStatus.succeeded).scalar() or 0
    failed = db.query(func.count(DeploymentRun.id)).filter(DeploymentRun.status == RunStatus.failed).scalar() or 0
    return {"total_projects": total_projects, "total_deployments": total_runs,
            "successful_deployments": succeeded, "failed_deployments": failed}

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Project, DeploymentRun, RunLog
from app.schemas import RunCreate, RunOut, LogOut
from app.services.pipeline import execute_demo_pipeline

router = APIRouter(prefix="/api", tags=["Deployments"])

@router.post("/projects/{project_id}/deployments", response_model=RunOut, status_code=201)
def create_deployment(project_id: int, payload: RunCreate, db: Session = Depends(get_db)):
    project = db.get(Project, project_id)
    if not project: raise HTTPException(status_code=404, detail="Project not found")
    run = DeploymentRun(project_id=project_id, **payload.model_dump())
    db.add(run); db.commit(); db.refresh(run)
    return execute_demo_pipeline(db, run)

@router.get("/deployments/{run_id}", response_model=RunOut)
def get_deployment(run_id: int, db: Session = Depends(get_db)):
    run = db.get(DeploymentRun, run_id)
    if not run: raise HTTPException(status_code=404, detail="Deployment not found")
    return run

@router.get("/deployments/{run_id}/logs", response_model=list[LogOut])
def deployment_logs(run_id: int, db: Session = Depends(get_db)):
    if not db.get(DeploymentRun, run_id): raise HTTPException(status_code=404, detail="Deployment not found")
    return db.query(RunLog).filter(RunLog.run_id == run_id).order_by(RunLog.created_at.asc()).all()

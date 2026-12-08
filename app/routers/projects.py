from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Project, DeploymentRun
from app.schemas import ProjectCreate, ProjectOut, RunOut
from app.services.pipeline import project_summary

router = APIRouter(prefix="/api/projects", tags=["Projects"])

@router.post("", response_model=ProjectOut, status_code=201)
def create_project(payload: ProjectCreate, db: Session = Depends(get_db)):
    project = Project(**payload.model_dump())
    db.add(project); db.commit(); db.refresh(project)
    return project

@router.get("", response_model=list[ProjectOut])
def list_projects(db: Session = Depends(get_db)):
    return db.query(Project).order_by(Project.created_at.desc()).all()

@router.get("/{project_id}", response_model=ProjectOut)
def get_project(project_id: int, db: Session = Depends(get_db)):
    project = db.get(Project, project_id)
    if not project: raise HTTPException(status_code=404, detail="Project not found")
    return project

@router.get("/{project_id}/summary")
def get_summary(project_id: int, db: Session = Depends(get_db)):
    if not db.get(Project, project_id): raise HTTPException(status_code=404, detail="Project not found")
    return project_summary(db, project_id)

@router.get("/{project_id}/runs", response_model=list[RunOut])
def project_runs(project_id: int, db: Session = Depends(get_db)):
    if not db.get(Project, project_id): raise HTTPException(status_code=404, detail="Project not found")
    return db.query(DeploymentRun).filter(DeploymentRun.project_id == project_id).order_by(DeploymentRun.started_at.desc()).all()

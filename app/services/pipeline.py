from datetime import datetime
from sqlalchemy.orm import Session
from app.models import Project, DeploymentRun, RunLog, RunStatus

def add_log(db: Session, run_id: int, message: str, level: str = "INFO"):
    db.add(RunLog(run_id=run_id, message=message, level=level))
    db.commit()

def execute_demo_pipeline(db: Session, run: DeploymentRun):
    # Deliberately simulated: this service does not execute shell commands,
    # deploy software, or connect to production infrastructure.
    run.status = RunStatus.running
    db.commit()
    steps = [
        ("INFO", "Pipeline accepted and execution record created."),
        ("INFO", f"Checkout stage: branch '{run.branch}', commit '{run.commit_sha}'."),
        ("INFO", "Build stage: simulated build completed."),
        ("INFO", "Test stage: simulated automated tests passed."),
        ("INFO", f"Deploy stage: simulated deployment to '{run.environment}'."),
    ]
    for level, message in steps:
        db.add(RunLog(run_id=run.id, level=level, message=message))
    run.status = RunStatus.succeeded
    run.finished_at = datetime.utcnow()
    db.commit()
    db.refresh(run)
    return run

def project_summary(db: Session, project_id: int):
    runs = db.query(DeploymentRun).filter(DeploymentRun.project_id == project_id).all()
    return {
        "total_runs": len(runs),
        "succeeded": sum(r.status == RunStatus.succeeded for r in runs),
        "failed": sum(r.status == RunStatus.failed for r in runs),
        "running": sum(r.status == RunStatus.running for r in runs),
        "latest_status": runs[-1].status.value if runs else "never_run",
    }

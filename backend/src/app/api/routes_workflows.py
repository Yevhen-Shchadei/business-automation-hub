from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import select, desc

from app.db.session import get_db
from app.db.models import WorkflowRun
from app.schemas.workflow import WorkflowRunRequest, WorkflowRunResponse
from app.services.workflow_runner import run_workflow

router = APIRouter(prefix="/workflows", tags=["workflows"])


@router.post("/run", response_model=WorkflowRunResponse)
def run(req: WorkflowRunRequest, db: Session = Depends(get_db)):
    output = run_workflow(req.name, req.payload)

    row = WorkflowRun(
        name=req.name,
        status="success",
        input={"payload": req.payload},
        output=output,
    )
    db.add(row)
    db.commit()
    db.refresh(row)

    return WorkflowRunResponse(id=row.id, name=row.name, status=row.status, output=row.output)


@router.get("/history")
def history(limit: int = 20, db: Session = Depends(get_db)):
    limit = max(1, min(limit, 200))
    stmt = select(WorkflowRun).order_by(desc(WorkflowRun.created_at)).limit(limit)
    rows = db.execute(stmt).scalars().all()

    return [
        {
            "id": r.id,
            "name": r.name,
            "status": r.status,
            "created_at": r.created_at.isoformat() + "Z",
        }
        for r in rows
    ]

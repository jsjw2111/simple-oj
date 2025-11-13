from celery import Celery
from ..database import SessionLocal
from ..models import Submission
from .runner import run_code_in_docker

# Celery 实例（实际项目中应从配置加载）
celery_app = Celery("judge", broker="redis://redis:6379/0", backend="redis://redis:6379/0")

@celery_app.task
def judge_submission(submission_id: int):
    db = SessionLocal()
    submission = db.query(Submission).filter(Submission.id == submission_id).first()
    if not submission:
        return

    submission.status = "running"
    db.commit()

    result = run_code_in_docker(submission.code, submission.language)

    submission.status = result["status"]
    submission.output = result["output"]
    db.commit()
    db.close()
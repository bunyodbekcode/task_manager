from sqlalchemy.orm import Session
from app.models.task import Task


def get_user_task(db: Session, task_id: int, user_id: int):
    # Ownership tekshiruvi: boshqa foydalanuvchining vazifasi topilmaydi.
    return db.query(Task).filter(Task.id == task_id, Task.user_id == user_id).first()

from fastapi import FastAPI
from app.database import Base, engine
from app import models  # noqa: F401 - modellarning metadata'sini ro'yxatdan o'tkazadi
from app.routers import auth, users, tasks

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Task Manager API",
    description="Foydalanuvchilar va vazifalarni boshqarish REST API",
    version="1.0.0",
)

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(tasks.router)


@app.get("/", tags=["Health"])
def root():
    return {"message": "Task Manager API ishlayapti"}

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.dependencies import get_current_user
from app.models.user import User
from app.schemas.user import UserRead, UserUpdate
from app.security import hash_password

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("/me", response_model=UserRead)
def read_me(current_user: User = Depends(get_current_user)):
    return current_user


@router.put("/me", response_model=UserRead)
def update_me(
    data: UserUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    changes = data.model_dump(exclude_unset=True)
    if "email" in changes and changes["email"] != current_user.email:
        exists = db.query(User).filter(User.email == changes["email"], User.id != current_user.id).first()
        if exists:
            raise HTTPException(status_code=409, detail="Bu email band")
    if "username" in changes and changes["username"] != current_user.username:
        exists = db.query(User).filter(User.username == changes["username"], User.id != current_user.id).first()
        if exists:
            raise HTTPException(status_code=409, detail="Bu username band")
    if "password" in changes:
        changes["hashed_password"] = hash_password(changes.pop("password"))
    for key, value in changes.items():
        setattr(current_user, key, value)
    db.commit()
    db.refresh(current_user)
    return current_user

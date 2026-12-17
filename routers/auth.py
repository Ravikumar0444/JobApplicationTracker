from fastapi import APIRouter , Depends , status , HTTPException
from sqlalchemy.orm import Session
from typing import Annotated
from database.database import get_db
from database.models import Users
from schemas.user import CreateUserRequest
from services.auth_service import hash_password

router = APIRouter(
    prefix = '/auth',
    tags = ['auth']
)


db_dependency = Annotated[Session , Depends(get_db)]


@router.post("/register" , status_code=status.HTTP_201_CREATED)
async def create_user(db: db_dependency ,
                       create_user_request: CreateUserRequest):

    # Check whether username already exists
    existing_user = db.query(Users).filter(Users.username == create_user_request.username).first()

    if existing_user:
        raise HTTPException(
            status_code=400 ,
            detail="username already exists"
        )
    
    # Check whether email already exists
    existing_email = db.query(Users).filter(Users.email == create_user_request.email).first()

    if existing_email:
        raise HTTPException(
            status_code=400,
            detail="Email already exists"
        )
    
    # Create new user
    create_user_model = Users(
        username = create_user_request.username,
        email = create_user_request.email,
        hashed_password = hash_password(create_user_request.password)
    )

    db.add(create_user_model)
    db.commit()



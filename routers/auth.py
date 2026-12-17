from fastapi import APIRouter , Depends , status , HTTPException
from sqlalchemy.orm import Session
from typing import Annotated
from database.database import get_db
from database.models import Users
from schemas.user import CreateUserRequest , UserResponse
from services.auth_service import (hash_password , authenticate_user , create_access_token , verify_access_token)
from fastapi.security import OAuth2PasswordRequestForm , OAuth2PasswordBearer

router = APIRouter(
    prefix = '/auth',
    tags = ['Auth']
)

oauth_bearer = OAuth2PasswordBearer(
    tokenUrl="/auth/login"
)

db_dependency = Annotated[Session , Depends(get_db)]


@router.post("/register" , status_code=status.HTTP_201_CREATED , response_model = UserResponse)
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
    db.refresh(create_user_model)

    return create_user_model


@router.post("/login")
async def login_user(form_data: Annotated[OAuth2PasswordRequestForm  , Depends()] ,
               db : db_dependency) :
    # Find user by username
    find_user = db.query(Users).filter(Users.username == form_data.username).first()
    if not find_user:
        raise HTTPException(
            status_code=401 , 
            detail='Invalid Username or password'
        )
    
    user = authenticate_user(form_data.username , form_data.password , db)
    if not user:
        raise HTTPException(status_code= status.HTTP_401_UNAUTHORIZED ,
                            detail = 'Could not validate users.')
    token = create_access_token(user.id)

    return {'access_token' : token , 'token_type': 'bearer'}

def get_current_user(token : Annotated[str , Depends(oauth_bearer)] ,
                     db : db_dependency):
    user_id = verify_access_token(token)

    if user_id is None:
        raise HTTPException(status_code= 401 ,
                            detail='Invalid or expired token' ,
                            headers={'WWW-Authenticate' : 'Bearer'}
                            )

    user = db.query(Users).filter(Users.id == user_id).first()

    if user is None:
        raise HTTPException(status_code=401 , 
                            detail='User not found')

    return user
        
    

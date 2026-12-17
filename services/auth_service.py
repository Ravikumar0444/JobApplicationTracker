from passlib.context import CryptContext
from dotenv import load_dotenv
import os
from database.models import Users
from datetime import datetime , timedelta , timezone
from jose import jwt , JWTError

load_dotenv()

bcrypt_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)


SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")
ACCESS_TOKEN_EXPIRE_MINUTES = int(
    os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", 30)
)

def hash_password(password: str):
    return bcrypt_context.hash(password)

def authenticate_user(username : str , password: str , db):
    user = db.query(Users).filter(Users.username == username).first()
    if not user:
        return False
    if not bcrypt_context.verify(password , user.hashed_password):
        return False
    return user

def create_access_token(user_id : int):
    encode = {'sub' : str(user_id)}
    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    encode.update({'exp' : expire})

    return jwt.encode(encode , SECRET_KEY , algorithm = ALGORITHM)

def verify_access_token(token : str):
    try:
        payload = jwt.decode(
            token , 
            SECRET_KEY,
        algorithms= [ALGORITHM]
        )

        user_id = payload.get("sub")

        if user_id is None:
            return None
        return user_id

    except JWTError:
       return None
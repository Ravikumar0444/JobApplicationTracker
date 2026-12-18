from typing import Annotated
from fastapi import APIRouter , Depends , status , HTTPException , Path , Query
from database.models import Users , Application
from routers.auth import get_current_user
from database.database import get_db
from sqlalchemy.orm import Session
from schemas.application import ApplicationCreated , ApplicationResponse


router = APIRouter(
    prefix = "/applications",
    tags = ["Application"]
)

db_dependency = Annotated[Session , Depends(get_db)]
user_dependency = Annotated[dict , Depends(get_current_user)]

@router.get("/my-profile")
def my_profile(user : user_dependency):
    return {
        "message" : "You are authenticated!",
        "username": user.username,
        "email": user.email
    }

@router.post("/application" ,status_code = status.HTTP_201_CREATED ,response_model= ApplicationResponse)
async def create_application(db : db_dependency ,
                             user : user_dependency ,
                             application_created : ApplicationCreated
                             ):
    if user is None:
        raise HTTPException(status_code=401 , 
                            detail="Authentication failed")
    user_application = Application(**application_created.model_dump() , user_id = user.id)

    db.add(user_application)
    db.commit()
    db.refresh(user_application)

    return user_application

@router.get("/" , status_code=status.HTTP_200_OK)
async def get_applications(user : user_dependency , db : db_dependency):

    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED , detail="Authentication failed")

    return db.query(Application).filter(Application.user_id == user.id).all()

@router.get("/application" , status_code=status.HTTP_200_OK)
async def get_applicaton_by(user : user_dependency ,
                            db : db_dependency,
                            company : str = Query(None),
                            status : str = Query(None),
                            job_role : str = Query(None),
                            sort_by: str = Query("application_date"),
                            order: str = Query("desc") 
                            ):
    if user is None:
        raise HTTPException(status_code=401 , detail="Authentication failed")
    user_query = db.query(Application).filter(Application.user_id == user.id)

    # Search by company name 
    if company:
        user_query = user_query.filter(Application.company_name.ilike(f"%{company}%"))

    # Filter by application status
    if status:
        user_query = user_query.filter(Application.status == status)

    # Find Application by job role
    if job_role:
        user_query = user_query.filter(Application.job_role.ilike(f"%{job_role}%"))

    # Sort by application date
    if sort_by == "application_date":
        if order == "asc":
            user_query = user_query.order_by(
                Application.application_date.asc()
            )

        elif order == "desc":
            user_query = user_query.order_by(
                Application.application_date.desc()
            )


    return user_query.all()


@router.get("/application/{application_id}" , status_code=status.HTTP_200_OK)
async def read_application(user : user_dependency , db : db_dependency , application_id: int = Path(gt = 0)):

    if user is None:
        raise HTTPException(status_code=401 , detail = "Authentication failed")

    user_model = db.query(Application).filter(Application.id == application_id).filter(Application.user_id == user.id).first()
    if user_model is not None:
        return user_model
    raise HTTPException(status_code = 404 , detail = "Not found")
                          

@router.put("/application/{application_id}" , status_code = status.HTTP_204_NO_CONTENT)
async def update_application(user: user_dependency ,
                             db:db_dependency ,
                             application_request: ApplicationCreated,
                             application_id: int = Path(gt =0)
                             ):

    if user is None:
        raise HTTPException(status_code=401 , detail= "Authentication failed")
    
    user_application = db.query(Application).filter(Application.id == application_id).filter(Application.user_id == user.id).first()
    if user_application is None:
        raise HTTPException(status_code= 404 , detail= "Not found")

    user_application.company_name = application_request.company_name
    user_application.job_role = application_request.job_role
    user_application.status = application_request.status
    user_application.application_date = application_request.application_date
    
    db.add(user_application)
    db.commit()
    db.refresh(user_application)


@router.delete("/application/{application_id}" , status_code = status.HTTP_204_NO_CONTENT)
async def delete_application(user: user_dependency ,
                             db:db_dependency ,
                             application_id: int = Path(gt =0)
                             ):
    if user is None:
        raise HTTPException(status_code=404 , detail="Authentication failed")
    
    user_application = db.query(Application).filter(Application.id == application_id).filter(Application.user_id == user.id).first()
    if user_application is None:
        raise HTTPException(status_code=404 , detail="Not Found")

    db.query(Application).filter(Application.id == application_id).filter(Application.user_id == user.id).delete()

    db.commit()
    

@router.get("/status/{status}" , status_code=status.HTTP_200_OK)
async def get_status(user: user_dependency , 
                     db: db_dependency ,
                     status: str):
    if user is None:
        raise HTTPException(status_code=404 , detail="Authentication failed")
    
    user_application = db.query(Application).filter(Application.status == status).filter(Application.user_id == user.id).all()
    if user_application is None:
        raise HTTPException(status_code=404 , detail= "Not found")

    return user_application
    


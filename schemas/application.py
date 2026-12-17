from pydantic import BaseModel , Field 
from datetime import date

class ApplicationCreated(BaseModel):
    company_name : str = Field(min_length=3)
    job_role: str
    status: str = "Applied"
    application_date: date

class ApplicationResponse(BaseModel):
    id : int
    company_name : str 
    job_role: str
    status: str 
    application_date: date

    model_config = {"from_attributes": True}



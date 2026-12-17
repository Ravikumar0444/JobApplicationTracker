from database.database import Base
from sqlalchemy import Column , String , Integer , Date , ForeignKey
from sqlalchemy.orm import relationship
from datetime import date

class Users(Base):
    __tablename__ = 'users'

    id = Column(Integer , primary_key= True , index = True)
    username = Column(String , unique= True , nullable = False)
    email = Column(String , unique = True , nullable = False)
    hashed_password = Column(String , nullable = False)
    applications = relationship("Application", back_populates="user")


class Application(Base):
    __tablename__ = 'applications'
    id = Column(Integer , primary_key = True , index = True)
    company_name = Column(String , nullable=False)
    job_role = Column(String , nullable=False)
    status = Column(String , default = "Applied")
    application_date = Column(Date , default = date.today)
    user_id = Column(Integer , ForeignKey('users.id'))
    user = relationship("Users", back_populates="applications")

from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import declarative_base
from flask_login import UserMixin


table_base = declarative_base()


class User(table_base, UserMixin):
    __tablename__ = 'users'


    id = Column(Integer, primary_key=True, nullable=False)
    login = Column(String(100), nullable=False)
    password = Column(String(100), nullable=False)

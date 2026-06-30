from sqlalchemy import create_engine,Column,Integer,String,Boolean
from sqlalchemy.orm import declarative_base


DB_URL = "sqlite:///database.db"

engine = create_engine(DB_URL)

Base = declarative_base()


class Userdb(Base):
    __tablename__ = 'user_database'

    id = Column(Integer, primary_key=True, unique=True, autoincrement=True)
    name = Column(String, primary_key=False)
    surname = Column(String, primary_key=False)
    email = Column(String, primary_key=False, unique=True)
    password = Column(String, primary_key=False, unique=True)
    is_admin = Column(Boolean, default=False)



Base.metadata.create_all(engine)






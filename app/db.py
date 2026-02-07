from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "sqlite:///./audit.db"

'''
    1. We allow multiple threads because FastAPI uses multiple threads, 
    and SQLAlchemy already makes sure only one thread touches SQLite at a time.
    2. create_engine() => it return the sqllite object for connectivity
    3. sessionmaker(
            autocommit => do not save anything without confirmation
            autoflush => do not make the changes
            bind => bind the create engine that is used as database   
        ) => sessionmaker is a factory that creates database sessions.
    4. SessionLocal => It is a session generator
    5. (Important) Base is class which is inherited by the user define model class.
       ex- class User(Base): => By doing this Base simply monitor all its child subclass 
       as per user make changes to them.
'''

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread":False}
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()

#This is Completed for study
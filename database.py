from sqlalchemy import create_engine
import sqlalchemy.ext.declarative as decl
import sqlalchemy.orm as orm
from sqlalchemy.orm import sessionmaker


## SQLALCHEMY DATABASE URL

engine=create_engine("sqlite:///./pizza_delivery.db",connect_args={"check_same_thread":False},
                     echo=True)


#engine = sqla.create_engine(
#    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
#    )
#sessionlocal class
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

#base class for models
Base = decl.declarative_base()

#dependency to get db session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
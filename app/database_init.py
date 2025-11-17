from app.database import engine
#engine is a db connection engine
#tells sqlalchemy what database to connect to
from app.models.user import Base
#sqlalchemy base class that is used by all db models

def init_db():
    Base.metadata.create_all(bind=engine)
    #base.metadata contains the structure of all tables in db
    #"Create all database tables for every model registered under Base, 
    # using this engine."

def drop_db():
    Base.metadata.drop_all(bind=engine)
    #delete all tables in the db that belong to the base models
if __name__ == "__main__":
    init_db() # pragma: no cover
from sqlalchemy import create_engine 
from sqlalchemy.orm import declarative_base , Session , sessionmaker


DATABASE_URL = "mysql+pymysql://san:12345@127.0.0.1/restaurant"

engine = create_engine(DATABASE_URL)



Sessionlocal = sessionmaker(bind = engine,
                            autoflush= False,
                            autocommit = False)

Base = declarative_base()


def get_db():
    db = Sessionlocal()
    try :
        yield db
    finally :
        db.close()
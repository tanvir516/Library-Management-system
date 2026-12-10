from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

#DATABASE_URL = "mysql+pymysql://root:root@localhost:3306/new_schema"
DATABASE_URL ="postgresql+psycopg2://library_management_system_picd_user:bSf7RrMlFYgws1ifE47etrK8wDaz9aGr@dpg-dcd6gpm8bjmc73bg44m0-a.oregon-postgres.render.com/library_management_system_picd"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
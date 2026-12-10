from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

#DATABASE_URL = "mysql+pymysql://root:root@localhost:3306/new_schema"
DATABASE_URL ="postgresql+psycopg2://student_managitragement_j5zl_user:ayoNpdrBXD9xKtwcioZXpH51Zp7Z7ZjJ@dpg-dcce1tq9lscs739p9c5g-a.oregon-postgres.render.com/student_management_j5zl"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
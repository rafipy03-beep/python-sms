from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# DATABASE_URL ="mysql+pymysql://root:root@localhost:3306/student_management"

DATABASE_URL ="postgresql+psycopg2://student_db_4ezv_user:zt8FnzYMMMJZw73AZNP1IgK8dQEQa4FC@dpg-dcce2mgae00c739dvkl0-a.oregon-postgres.render.com/student_db_4ezv"
engine=create_engine(DATABASE_URL)
SessionLocal=sessionmaker(autocommit=False, autoflush=False,bind=engine)
Base = declarative_base()

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# mysql+pymysql://<user>:<password>@<host>:<port>/<database>
DATABASE_URL = "mysql+pymysql://root:root@localhost:3306/studentmanage"
#DATABASE_URL = "postgresql+psycopg2://newstdmanage_user:3H7PSWfWVbzdDD1OJKnkFuF4xKgemJjr@dpg-dcqc79oae00c73fgijp0-a.oregon-postgres.render.com/newstdmanage"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

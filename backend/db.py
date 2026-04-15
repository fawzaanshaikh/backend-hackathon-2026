from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "postgresql://doadmin:AVNS_8q_5GROpUeQe2p5jTLK@db-postgresql-blr1-03991-do-user-22261195-0.f.db.ondigitalocean.com:25060/defaultdb?sslmode=require"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()
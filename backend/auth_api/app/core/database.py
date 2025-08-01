from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from app.core.config import settings

# Tạo URL kết nối DB
SQLALCHEMY_DATABASE_URL = settings.DATABASE_URL

# Tạo engine SQLAlchemy
engine = create_engine(SQLALCHEMY_DATABASE_URL)

# Tạo SessionLocal
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Tạo Base class
Base = declarative_base()

# Dependency
def get_db():
    """
    Tạo và cung cấp database session cho các endpoints
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

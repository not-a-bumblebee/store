from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

engine = create_engine("sqlite:///foodlibrary.db", echo=True)
Session = sessionmaker(bind=engine)

from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker
from datetime import datetime
import os

# Create context directory if it doesn't exist
os.makedirs("context", exist_ok=True)

DATABASE_URL = "sqlite:///./context/agent_traces.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class AgentTrace(Base):
    __tablename__ = "agent_traces"
    
    id = Column(Integer, primary_key=True, index=True)
    run_id = Column(String, index=True)
    agent_name = Column(String, index=True)
    input_data = Column(Text)
    output_data = Column(Text)
    timestamp = Column(DateTime, default=datetime.utcnow)

# Create tables
Base.metadata.create_all(bind=engine)

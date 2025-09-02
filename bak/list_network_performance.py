from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import declarative_base, sessionmaker
from pydantic import BaseModel

# SQLAlchemy setup
DATABASE_URL = "sqlite:///../network_performance.db"
engine = create_engine(DATABASE_URL, echo=False)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

class NetworkPerformance(Base):
    __tablename__ = "network_performance"
    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(String)
    latency = Column(Float)
    bandwidth = Column(Float)
    packet_loss = Column(Float)

class NetworkPerformanceModel(BaseModel):
    id: int
    timestamp: str
    latency: float
    bandwidth: float
    packet_loss: float

    class Config:
        from_attributes = True
        orm_mode = True

def list_network_performance():
    session = SessionLocal()
    rows = session.query(NetworkPerformance).all()
    result = [NetworkPerformanceModel.from_orm(row) for row in rows]
    session.close()
    return result

if __name__ == "__main__":
    for entry in list_network_performance():
        print(entry)

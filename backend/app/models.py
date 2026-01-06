from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.sql import func
from .db import Base

class RouteJob(Base):
    __tablename__ = 'route_jobs'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    status = Column(String(50), default='pending')

class RouteResult(Base):
    __tablename__ = 'route_results'
    id = Column(Integer, primary_key=True, index=True)
    job_id = Column(Integer)
    route_geojson = Column(String)  # store polyline or GeoJSON
    total_time = Column(Float)
    total_distance = Column(Float)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
from sqlalchemy import Column, Integer, String, ForeignKey, JSON, Text
from database import Base


class Project(Base):
    __tablename__ = "projects"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)


class DrawingPackage(Base):
    __tablename__ = "drawing_packages"

    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey("projects.id"))
    name = Column(String)


class Drawing(Base):
    __tablename__ = "drawings"

    id = Column(Integer, primary_key=True, index=True)
    package_id = Column(Integer, ForeignKey("drawing_packages.id"))
    title = Column(String)
    revision = Column(String)
    file_path = Column(String)
    metadata_json = Column(JSON)
    ocr_text = Column(String)

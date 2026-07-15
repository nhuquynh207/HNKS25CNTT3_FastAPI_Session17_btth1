from database import Base
from sqlalchemy import Column,Integer,String,Float,ForeignKey,Table
from sqlalchemy.orm import relationship

Association_Table = Table(
    "package_truck",
    Base.metadata,
    Column("package_id",ForeignKey('packages.id'),primary_key=True),
    Column("truck_id",ForeignKey('trucks.id'),primary_key=True)
    )

class Wearehouse(Base):
    __tablename__ = "wearehouses"
    id = Column(Integer,primary_key=True,autoincrement=True)
    warehouse_name = Column(String(100),nullable=False)
    location = Column(String(100),nullable=False)

    packages = relationship("Package",back_populates="warehouse")

class Package(Base):
    __tablename__ = "packages"

    id = Column(Integer,primary_key=True)
    package_code= Column(String(100),nullable=False,unique=True)
    weight = Column(Float,nullable=False)
    warehouse_id = Column(Integer,ForeignKey('wearehouses.id'),nullable=False)
    
    warehouse=relationship("Wearehouse",back_populates="packages")
    waybill = relationship("Waybill",back_populates="package",uselist=False)
    trucks = relationship("Truck",secondary=Association_Table,back_populates="packages")

class Waybill(Base):
    __tablename__ = "waybills"
    id = Column(Integer,primary_key=True,autoincrement=True)
    tracking_number = Column(String(255))
    shipping_status = Column(String(25),nullable=False)
    package_id = Column(Integer,ForeignKey('packages.id'),unique=True)

    package = relationship("Package",back_populates="waybill")

class Truck(Base):
    __tablename__ = "trucks"
    id = Column(Integer,primary_key=True)
    license_plate = Column(String(100))

    packages = relationship(
        "Package",
        secondary=Association_Table,
        back_populates="trucks")


      

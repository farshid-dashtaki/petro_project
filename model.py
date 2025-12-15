from sqlalchemy import create_engine, text, Column, String, Integer, Float
from sqlalchemy.orm import declarative_base, sessionmaker

# ساخت engine اولیه برای ایجاد دیتابیس
engine = create_engine("mysql+mysqlconnector://root:IOTCS24QW76@localhost")

# ایجاد دیتابیس در صورت عدم وجود
with engine.connect() as conn:
    conn.execute(text("CREATE DATABASE IF NOT EXISTS petro_employees_db"))

# اتصال به دیتابیس اصلی پروژه
engine = create_engine("mysql+mysqlconnector://root:IOTCS24QW76@localhost/petro_employees_db")

Base = declarative_base()

RobotFactory = sessionmaker(bind=engine)
# سشن اصلی دیتابیس
petro = RobotFactory()

class Employee(Base):
    """جدول employees"""
    __tablename__ = "employees" # نام جدول در MySQL

    id = Column(Integer, primary_key=True, autoincrement=True)
    personal_no = Column(Integer, nullable=False)
    first_name = Column(String(50), nullable=False)
    last_name = Column(String(50), nullable=False)
    national_id = Column(String(10), nullable=False)
    department = Column(String(50), nullable=False)
    position = Column(String(50), nullable=False)
    employment_type = Column(String(20), nullable=False)
    birth_date = Column(String(10), nullable=False)
    hire_date = Column(String(10), nullable=False)
    base_salary = Column(Float, nullable=False)
    status = Column(String(20), nullable=False)
    mobile_no = Column(String(11), nullable=False)
    photo_path = Column(String(255), nullable=False)

# ایجاد جدول‌ها در دیتابیس
Base.metadata.create_all(engine)


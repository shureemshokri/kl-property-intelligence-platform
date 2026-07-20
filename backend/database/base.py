# why need base class? - every ORM model will inherit from Base
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass

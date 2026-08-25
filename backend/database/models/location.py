from sqlalchemy import Float, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.database.base import Base

# same as SQL database command
# CREATE TABLE locations (
#     id INTEGER PRIMARY KEY,
#     city VARCHAR(100),
#     district VARCHAR(100),
#     postcode VARCHAR(10),
#     latitude FLOAT,
#     longitude FLOAT
# );


class Location(Base):
    __tablename__ = "locations"

    id: Mapped[int] = mapped_column(primary_key=True)
    city: Mapped[str] = mapped_column(String(100), nullable=False)
    district: Mapped[str] = mapped_column(String(100), nullable=False)
    postcode: Mapped[str | None] = mapped_column(String(10))
    latitude: Mapped[float | None] = mapped_column(Float)
    longitude: Mapped[float | None] = mapped_column(Float)

    properties = relationship(
        "Property",
        back_populates="locations",
    )

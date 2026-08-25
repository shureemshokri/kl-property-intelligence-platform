from datetime import datetime

from sqlalchemy import ForeignKey, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.database.base import Base


class Property(Base):
    __tablename__ = "properties"

    id: Mapped[int] = mapped_column(primary_key=True)

    title: Mapped[str] = mapped_column(String(500), nullable=False)

    listing_url: Mapped[str] = mapped_column(
        String(1000), unique=True, nullable=False, index=True
    )

    property_type: Mapped[str | None] = mapped_column(String(100), nullable=True)

    tenure: Mapped[str | None] = mapped_column(String(50), nullable=True)

    bedrooms: Mapped[int | None] = mapped_column(nullable=True)

    bathrooms: Mapped[int | None] = mapped_column(nullable=True)

    built_up_area_sqft: Mapped[float | None] = mapped_column(nullable=True)

    land_area_sqft: Mapped[float | None] = mapped_column(nullable=True)

    land_area_sqft: Mapped[float | None] = mapped_column(
        nullable=True,
    )

    asking_price: Mapped[float | None] = mapped_column(
        Numeric(15, 2),
        nullable=True,
    )

    year_built: Mapped[int | None] = mapped_column(
        nullable=True,
    )

    location_id: Mapped[int] = mapped_column(
        ForeignKey("locations.id"),
        nullable=False,
        index=True,
    )

    developer_id: Mapped[int | None] = mapped_column(
        ForeignKey("developers.id"),
        nullable=True,
        index=True,
    )

    created_at: Mapped[datetime] = mapped_column(
        default=datetime.utcnow,
        nullable=False,
    )

    updated_at: Mapped[datetime] = mapped_column(
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
        nullable=False,
    )

    location = relationship(
        "Location",
        back_populates="properties",
    )

    developer = relationship(
        "Developer",
        back_populates="properties",
    )

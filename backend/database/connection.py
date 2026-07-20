from sqlalchemy import create_engine

from backend.database.config import DATABASE_URL

# from backend.database.config import settings

# DATABASE_URL = URL.create(
#     drivername="postgresql+psycopg",
#     username=settings.DB_USER,
#     password=settings.DB_PASSWORD,
#     host=settings.DB_HOST,
#     port=int(settings.DB_PORT),
#     database=settings.DB_NAME,
# )

engine = create_engine(
    DATABASE_URL,
    echo=True,  # will disable this in prod
)

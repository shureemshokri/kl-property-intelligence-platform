from sqlalchemy import text

from backend.database.connection import engine

with engine.connect() as connection:
    result = connection.execute(text("SELECT version();"))

    print("Connected succesfully!")
    print(result.fetchone())

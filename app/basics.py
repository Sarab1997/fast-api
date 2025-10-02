from sqlalchemy import create_engine, Integer, String, Float, Column, text
from sqlalchemy.orm import declarative_base, sessionmaker, relationship
from urllib.parse import quote_plus
from app.config import settings
# Your credentials
username = "postgres"  # Database owner
password = "Sarabjot@123"  # Your password with @ symbol
host = "localhost"
port = "5432"
database = "fastapi"

# URL encode the password to handle the @ symbol
encoded_password = quote_plus(password)


DATABASE_URL=f'postgresql+psycopg2://{settings.database_username}:{quote_plus(settings.database_password)}@{settings.database_hostname}:{settings.database_port}/{settings.database_name}'


# engine = create_engine(f'postgresql+psycopg2://{username}:{encoded_password}@{host}:{port}/{database}', echo=True)

engine=create_engine(DATABASE_URL)

# with engine.connect() as connection:
#     result = connection.execute(text('SELECT \'hello\''))
#     print(result.all())
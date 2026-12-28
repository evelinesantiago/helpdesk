import os

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg://helpdesk:helpdesk@localhost:5432/helpdesk",
)
APP_NAME = os.getenv("APP_NAME", "Helpdesk API")

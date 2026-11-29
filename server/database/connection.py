import os
from dotenv import load_dotenv
from pathlib import Path

from cs50 import SQL


load_dotenv()

DATABASE_TYPE = os.getenv("DATABASE_TYPE", "sqlite").lower()

def get_database():
    if DATABASE_TYPE == "sqlite":
        database_url = os.getenv(
            "DATABASE_URL",
            "sqlite:///data/todo.db"
        )
        db_path = Path(database_url.replace("sqlite:///", "", 1))
        db_path.parent.mkdir(parents=True, exist_ok=True)
        db_path.touch(exist_ok=True)

    elif DATABASE_TYPE == "postgresql":
        database_url = os.getenv("DATABASE_URL")
        if not database_url:
            raise ValueError("DATABASE_URL is missing")
        
        # from psycopg_pool import ConnectionPool
        # pool = ConnectionPool(
        #     conninfo=database_url,
        #     min_size=1,
        #     max_size=5,
        #     timeout=10,
        #     open=True
        # )

        # import atexit
        # atexit.register(pool.close)
        # return pool

    
    else:
        raise ValueError("Unsupported database type")
    
    return SQL(database_url)

db = get_database()


def build_schema():
    base_dir = Path(__file__).resolve().parent.parent

    if DATABASE_TYPE == "sqlite":
        schema_file = base_dir / "schemas" / "schema.sql"
    elif DATABASE_TYPE == "postgresql":
        schema_file = base_dir / "schemas" / "pg-schema.sql"
    else:
        raise ValueError("Unsupported database")

    with open(schema_file, "r") as file:
        sql_commands = file.read().split(';')
    for command in sql_commands:
        if command.strip():
            db.execute(command)
    
    print(f"{DATABASE_TYPE} schema initialized")


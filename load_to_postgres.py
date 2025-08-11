import os
import pandas as pd
from sqlalchemy import create_engine
from config import DB_PASS

BASE_PATH = "data/"
DB_USER = "weather_user"
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "weather_db"


def load_csv_to_postgres(csv_path: str, table_name: str):
    df = pd.read_csv(csv_path)
    conn_url = (
        f"postgresql+psycopg2://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    )
    engine = create_engine(conn_url)

    df.to_sql(table_name, engine.connect(), if_exists="append", index=False)

    print(f"{csv_path} added to {table_name} table.")


if __name__ == "__main__":
    csv_files = sorted([f for f in os.listdir(BASE_PATH) if f.endswith(".csv")])
    latest_csv = os.path.join(BASE_PATH, csv_files[-1])
    load_csv_to_postgres(latest_csv, "weather_data")

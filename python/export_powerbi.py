import os
import pandas as pd
from sqlalchemy import URL, create_engine

DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
if not DB_USER or not DB_PASSWORD:
    raise RuntimeError("Defina DB_USER e DB_PASSWORD antes de executar.")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "5432")
DB_NAME = os.getenv("DB_NAME", "ecommerce")

OUTPUT_DIR = "data"

engine = create_engine(
    URL.create(
        "postgresql+psycopg2", username=DB_USER, password=DB_PASSWORD,
        host=DB_HOST, port=int(DB_PORT), database=DB_NAME,
    )
)

os.makedirs(OUTPUT_DIR, exist_ok=True)

queries = {
    "fact_sales": "SELECT * FROM fact_sales;",
    "customer_summary": "SELECT * FROM customer_summary;",
    "monthly_sales": "SELECT * FROM monthly_sales;",
    "customer_revenue_rank": "SELECT * FROM customer_revenue_rank;",
    "repeat_rate": "SELECT * FROM repeat_rate;"
}

for name, query in queries.items():
    df = pd.read_sql(query, engine)
    df.to_csv(os.path.join(OUTPUT_DIR, f"{name}.csv"), index=False)

print("Exportado.")

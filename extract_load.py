import pandas as pd
from sqlalchemy import create_engine

# read CSV file
df = pd.read_csv("data/raw_sales.csv")

# create SQLite database (simple database file)
engine = create_engine("sqlite:///elt_pipeline.db")

# load data into database
df.to_sql("raw_sales", engine, if_exists="replace", index=False)

print("Data loaded successfully")

import pandas as pd
from sqlalchemy import create_engine
import os

# --- SETTINGS ---
DB_NAME = 'consumer360'
DB_USER = 'postgres'
DB_PASS = '12345678'  # <--- CHANGE THIS!
DB_HOST = 'localhost'

# Connect to the Database
connection_str = f'postgresql+psycopg2://{DB_USER}:{DB_PASS}@{DB_HOST}:5432/{DB_NAME}'
engine = create_engine(connection_str)

print(f"Working in folder: {os.getcwd()}")

# Load and Push
try:
    df = pd.read_csv('retail_sales_dataset.csv')
    print(f"Found CSV with {len(df)} rows.")
    
    # Fix column names to match SQL
    df.columns = ['transaction_id', 'sale_date', 'customer_id', 'gender', 'age', 
                  'product_category', 'quantity', 'price_per_unit', 'total_amount']
    
    df.to_sql('retail_sales', engine, if_exists='append', index=False)
    print("SUCCESS! Data is in the database.")
    
except Exception as e:
    print(f"Error: {e}")
import pandas as pd
from sqlalchemy import create_engine
import datetime as dt

# --- CONFIGURATION ---
DB_NAME = 'consumer360'
DB_USER = 'postgres'
DB_PASS = '12345678'  # <--- CHANGE THIS!
DB_HOST = 'localhost'

# Connect to the Database
connection_str = f'postgresql+psycopg2://{DB_USER}:{DB_PASS}@{DB_HOST}:5432/{DB_NAME}'
engine = create_engine(connection_str)

print("--- Starting Analytics Engine ---")

# 1. Pull Data from SQL
# We don't read the CSV anymore. We read from the Database (The Professional Way).
sql_query = "SELECT * FROM retail_sales"
df = pd.read_sql(sql_query, engine)
print(f"1. Data Pulled from SQL: {len(df)} transactions found.")

# 2. Data Prep
# Convert 'sale_date' to a real Date format so Python can do math on it
df['sale_date'] = pd.to_datetime(df['sale_date'])

# Set the "Analysis Date" to 1 day after the last purchase in the data
current_date = df['sale_date'].max() + dt.timedelta(days=1)

# 3. Calculate RFM (Recency, Frequency, Monetary)
rfm = df.groupby('customer_id').agg({
    'sale_date': lambda x: (current_date - x.max()).days, # Recency: How many days ago?
    'transaction_id': 'count',                            # Frequency: How many times?
    'total_amount': 'sum'                                 # Monetary: How much money?
}).reset_index()

# Rename columns to be clearer
rfm.columns = ['Customer_ID', 'Recency', 'Frequency', 'Monetary']

# 4. Scoring (The Logic)
# We split people into 5 groups (1=Bad, 5=Good) using "qcut"
labels = [1, 2, 3, 4, 5]

# Recency: Lower days = Better score (So we reverse the labels: 5, 4, 3...)
rfm['R_Score'] = pd.qcut(rfm['Recency'], q=5, labels=[5, 4, 3, 2, 1])

# Frequency: Higher count = Better score
# (Note: Since everyone bought 1 time in this dataset, we use .rank to force a score, 
# but in real life, this differentiates frequent buyers)
rfm['F_Score'] = pd.qcut(rfm['Frequency'].rank(method='first'), q=5, labels=labels)

# Monetary: Higher money = Better score
rfm['M_Score'] = pd.qcut(rfm['Monetary'], q=5, labels=labels)

# Create the "RFM Segment" (e.g., "555" is the best)
rfm['RFM_Score'] = rfm['R_Score'].astype(str) + rfm['F_Score'].astype(str) + rfm['M_Score'].astype(str)

# 5. Define Customer Segments (Naming them)
def segment_customer(row):
    r = int(row['R_Score'])
    m = int(row['M_Score'])
    
    if r >= 4 and m >= 4:
        return 'Champion'       # Bought recently + Spent a lot
    elif r >= 3 and m >= 3:
        return 'Loyal'          # Good spender, regular
    elif r <= 2 and m >= 4:
        return 'At Risk'        # Big spender, but hasn't visited in a while!
    elif r <= 2 and m <= 2:
        return 'Lost'           # Low spender, hasn't visited in ages
    else:
        return 'Potential'      # Somewhere in the middle

rfm['Segment'] = rfm.apply(segment_customer, axis=1)

# 6. Save the Results
rfm.to_csv('rfm_analysis_results.csv', index=False)
print("2. Analysis Complete!")
print("3. File 'rfm_analysis_results.csv' has been created.")
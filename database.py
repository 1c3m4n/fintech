import psycopg2
import pandas as pd
import logging

logging.basicConfig(level=logging.INFO)


def get_db_connection():
    conn = psycopg2.connect(
        host="localhost",
        database="budget",
        user="user",
        password="password"
    )
    return conn

def create_transactions_table():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id SERIAL PRIMARY KEY,
            date DATE NOT NULL,
            account TEXT,
            iban TEXT,
            description TEXT NOT NULL,
            counterparty TEXT,
            amount REAL NOT NULL,
            category TEXT,
            UNIQUE(account, date, amount, iban)
        );
    """)
    conn.commit()
    cur.close()
    conn.close()

def insert_transactions(df):
    conn = get_db_connection()
    cur = conn.cursor()
    logging.info(f"Inserting {len(df)} transactions into the database.")
    logging.info(f"Columns: {df.columns}")
    logging.info(f"Data types: {df.dtypes}")
    logging.info(f"Sample data:\n{df.head()}")
    for index, row in df.iterrows():
        logging.info(f"Inserting row {index}: {row}")
        logging.info(f"Category: {row['category']}")
        cur.execute(
            """
            INSERT INTO transactions (date, account, iban, description, counterparty, amount, category)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            ON CONFLICT (account, date, amount, iban) DO UPDATE
            SET category = CASE
                WHEN EXCLUDED.category <> '' THEN EXCLUDED.category
                ELSE transactions.category
            END
            """,
            (row['date'], str(row['account']), row['iban'], row['description'], row['counterparty'], row['amount'], row['category'])
        )
    conn.commit()
    cur.close()
    conn.close()

def get_transactions():
    conn = get_db_connection()
    df = pd.read_sql_query("SELECT * FROM transactions", conn)
    conn.close()
    return df

import pandas as pd
import re
from datetime import datetime

def preprocess_bank_file(file):
    df = pd.read_csv(file, sep="\t", header=None)

    # Detect ABN/ICS-style 8-column layout
    if df.shape[1] == 8:
        df.columns = [
            "account", "Currency", "BookDate",
            "BalanceBefore", "BalanceAfter", "TransactionDate",
            "Amount", "DescriptionRaw"
        ]

        # Parse date fields (YYYYMMDD → YYYY-MM-DD)
        def parse_date(x):
            try:
                return datetime.strptime(str(x), "%Y%m%d").date()
            except Exception:
                return pd.NaT
        df["date"] = df["TransactionDate"].apply(parse_date)

        # Normalize amount (comma → dot)
        df["amount"] = (
            df["Amount"]
            .astype(str)
            .str.replace(",", ".", regex=False)
            .astype(float)
        )

        # Clean spacing in description
        df["description"] = (
            df["DescriptionRaw"]
            .astype(str)
            .str.replace(r"\s+", " ", regex=True)
            .str.strip()
        )

        # Extract IBAN
        df["iban"] = df["description"].str.extract(r"IBAN:\s*(\S+)", expand=False)
        df["iban"] = df["iban"].fillna(df["description"].str.extract(r"Incassant:\s*(\S+)", expand=False))
        df["iban"] = df["iban"].fillna(df["description"].str.extract(r"/IBAN/(\S+)", expand=False))
        df["iban"] = df["iban"].fillna("")

        s_naam = df["description"].str.extract(r"Naam:\s*([^:]+?)(?:\s+Omschrijving:|\s+Machtiging:|\s+Kenmerk:|$)", expand=False)
        s_trtp = df["description"].str.extract(r"/NAME/([^/]+)", expand=False)
        s_bea = df["description"].str.extract(r"^BEA,([^,]+)", expand=False)

        df["counterparty"] = s_naam.fillna(s_trtp).fillna(s_bea)

        df["counterparty"] = df["counterparty"].str.strip()
        df["counterparty"] = df["counterparty"].str.replace(r"^Apple Pay ", "", regex=True)

        # Extract reference (Kenmerk)
        df["reference"] = df["description"].str.extract(r"Kenmerk:\s*([^\s].+)", expand=False)
        df["reference"] = df["reference"].str.strip()

        # Fallbacks if no matches found
        df["counterparty"] = df["counterparty"].fillna(df["description"])

        # Handle NLOV public transport transactions
        df.loc[df["counterparty"].str.startswith("NLOV"), "counterparty"] = "Public Transport"
        df["reference"] = df["reference"].fillna("")

        # Keep the important columns only
        df = df[["date", "account", "iban", "counterparty", "description", "reference", "amount"]]

    else:
        # fallback for simple tab-separated exports
        df = pd.read_csv(file, sep="\t|,", engine="python")
        df.columns = [c.strip() for c in df.columns]

        if "Description" not in df.columns:
            df["Description"] = df.iloc[:, -1]
        if "Amount" not in df.columns:
            df["Amount"] = df.select_dtypes(include=["float", "int"]).iloc[:, 0]
        if "Date" not in df.columns:
            df["Date"] = pd.to_datetime(df.iloc[:, 0], errors="coerce")

        df["account"] = ""
        df["iban"] = ""
        df["counterparty"] = df["Description"]
        df["reference"] = ""
        df.rename(columns={"Date": "date", "Description": "description", "Amount": "amount"}, inplace=True)
        df = df[["date", "account", "iban", "counterparty", "description", "reference", "amount"]]

    return df

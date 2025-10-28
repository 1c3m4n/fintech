import json
import os
from rapidfuzz import process
import pandas as pd

LEARNING_FILE = "merchants.json"

def get_suggestions(df):
    if os.path.exists(LEARNING_FILE):
        with open(LEARNING_FILE, "r", encoding="utf-8") as f:
            known_merchants = json.load(f)
    else:
        known_merchants = {}

    def suggest_category(counterparty):
        if not known_merchants:
            return ""
        match = process.extractOne(str(counterparty), known_merchants.keys())
        if match and match[1] > 80:
            return known_merchants[match[0]]
        return ""

    df["category"] = df["counterparty"].apply(suggest_category)
    return df

def learn_new_categories(df):
    if os.path.exists(LEARNING_FILE):
        with open(LEARNING_FILE, "r", encoding="utf-8") as f:
            known_merchants = json.load(f)
    else:
        known_merchants = {}

    new_entries = 0
    for _, row in df.iterrows():
        counterparty = str(row["counterparty"]).strip()
        cat = str(row["category"]).strip()
        if cat and counterparty:
            if counterparty not in known_merchants or known_merchants[counterparty] != cat:
                known_merchants[counterparty] = cat
                new_entries += 1

    if new_entries > 0:
        with open(LEARNING_FILE, "w", encoding="utf-8") as f:
            json.dump(known_merchants, f, indent=2, ensure_ascii=False)
    
    return new_entries

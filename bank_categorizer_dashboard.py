import pandas as pd
from io import BytesIO
from rapidfuzz import process
import streamlit as st
import json
import os
from datetime import datetime
from preprocess import preprocess_bank_file
import database
import suggestions

# --- SETTINGS ---
st.set_page_config(page_title="💳 Budget Dashboard", layout="wide")
st.title("💳 Personal Finance Categorizer & Dashboard")

# --- Create database table ---
database.create_transactions_table()

# --- Load data from database ---
df = database.get_transactions()
df['category'] = df['category'].fillna('')


# --- File upload ---
uploaded_file = st.file_uploader("Upload your bank statement (.tsv)", type=["tsv", "txt"])
if uploaded_file:
    new_df = preprocess_bank_file(uploaded_file)
    st.write("New transactions to be added:")
    
    # Add category and suggested columns
    new_df["category"] = ""
    
    # Get suggestions
    new_df = suggestions.get_suggestions(new_df)
    
    st.subheader("📝 Categorize New Transactions")
    options = new_df['category'].unique()
    
    #Make it editable
    st.data_editor(
        new_df,
        num_rows="dynamic",
        column_config={
            "category": st.column_config.TextColumn(),
        },
        hide_index=True,
    )


    # --- Learning + Export ---
    if st.button("💾 Save New Transactions to Database"):
        # Learn new categories
        new_entries = suggestions.learn_new_categories(new_df)

        database.insert_transactions(new_df)
        
        st.success(f"✅ Learned {new_entries} new categories!")
        st.success("✅ Saved new transactions to the database!")

        df = database.get_transactions()
        df['category'] = df['category'].fillna('')


# --- Display all transactions ---
st.subheader("All Transactions")
st.write(df)


# --- Summary dashboard ---
if not df.empty:
    st.subheader("📊 Spending Dashboard")

    data = df.copy()
    data["month"] = pd.to_datetime(data["date"]).dt.to_period("M").astype(str)
    data["amount"] = pd.to_numeric(data["amount"], errors="coerce")

    # Separate income and expenses
    data["type"] = data["amount"].apply(lambda x: "Income" if x > 0 else "Expense")

    # Spending by category
    cat_summary = (
        data[data["amount"] < 0]
        .groupby("category")["amount"]
        .sum()
        .abs()
        .sort_values(ascending=False)
    )

    st.subheader("🥧 Spending by Category")
    st.bar_chart(cat_summary)

    # Monthly spending trend
    month_summary = data.groupby("month")["amount"].sum()
    st.subheader("📈 Monthly Net Balance (Income - Expenses)")
    st.line_chart(month_summary)

    # Income vs Expenses per month
    income_expense = data.groupby(["month", "type"])["amount"].sum().unstack().fillna(0)
    st.subheader("💵 Income vs Expenses")
    st.bar_chart(income_expense)

    # Export Excel
    output = BytesIO()
    df.to_excel(output, index=False)
    output.seek(0)
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M")
    file_name = f"categorized_budget_{timestamp}.xlsx"

    st.download_button(
        "📥 Download Categorized Excel",
        data=output,
        file_name=file_name,
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

else:
    st.info("Upload a bank statement to begin or view your existing transactions.")

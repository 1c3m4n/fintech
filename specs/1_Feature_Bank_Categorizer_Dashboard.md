# Feature: Bank Categorizer Dashboard

## Description

This feature provides a web-based dashboard to categorize bank transactions. It allows users to upload bank statements, automatically suggests categories based on past transactions, allows for manual categorization, and then saves the categorized transactions to a database. The dashboard also provides visualizations of spending habits.

## Todos

- [x] Load transaction data from a TSV file.
- [x] Load merchant-to-category mappings from a JSON file.
- [x] Preprocess the transaction data.
- [x] Categorize transactions based on the merchant mappings.
- [x] Display the categorized transactions in a Streamlit dashboard.
- [x] Allow users to edit categories directly in the dashboard.
- [x] Add more charts and visualizations to the dashboard.
- [x] Save new transactions to a database.
- [x] Learn new merchant-to-category mappings from user input.
- [x] Export categorized data to Excel.
- [ ] Add support for bunq bank statements.
- [ ] Add support for CAMT files.

## Decisions

- **Dashboard Framework:** Streamlit is used for its simplicity and speed in creating data applications.
- **Data Manipulation:** Pandas is used for all data loading and manipulation tasks.
- **Database:** A SQLite database is used to store all transactions, managed via `database.py`.
- **Merchant Mapping:** A simple JSON file (`merchants.json`) is used to store the mapping of merchants to categories. The system automatically learns new mappings.
- **Supported Formats:** The application will initially support ABN AMRO TSV files, with future support for bunq and CAMT formats.

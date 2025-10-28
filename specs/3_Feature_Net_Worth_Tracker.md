# Feature: Net Worth Tracker

## Description

This feature will calculate and display the user's total net worth by aggregating data from various investment and bank accounts.

## Todos

- [ ] Load investment data from Degiro (CSV).
- [ ] Load investment data from Peaks (CSV).
- [ ] Load investment data from ABN AMRO investment accounts (CSV).
- [ ] Calculate bank account balances from imported statements.
- [ ] Calculate the total net worth.
- [ ] Display the total net worth as a value over time chart.
- [ ] Add historical net worth tracking and visualization.

## Decisions

- **Data Sources:** The feature will support CSV data from Degiro, Peaks, and ABN AMRO investment accounts.
- **Bank Account Balance:** The balance will be calculated from the transactions in the imported bank statements.
- **Dashboard Integration:** The net worth information will be displayed as a new section in the main dashboard, showing the value over time.
- **Update Mechanism:** The net worth data will be updated manually by the user.
- **Currency:** All calculations will be normalized to a single currency (e.g., EUR).

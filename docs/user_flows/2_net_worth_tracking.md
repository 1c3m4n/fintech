# User Flow: Net Worth Tracking

This document describes the user flow for tracking net worth.

```mermaid
graph TD
    A[User navigates to the Net Worth page] --> B{Is there investment data?}
    B -- No --> C[User navigates to the Import page]
    C --> D[User uploads investment CSV files]
    D --> E[Application processes the files]
    E --> F[Application displays the net worth over time]
    B -- Yes --> F
    F --> G[User reviews the net worth chart]
```

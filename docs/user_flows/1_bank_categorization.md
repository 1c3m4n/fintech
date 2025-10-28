# User Flow: Bank Categorization

This document describes the user flow for categorizing bank transactions.

```mermaid
graph TD
    A[User starts the application] --> B{Is there a bank statement?}
    B -- No --> C[User navigates to the Import page]
    C --> D[User uploads a bank statement file]
    D --> E[Application processes the file]
    E --> F[Application displays categorized transactions]
    B -- Yes --> F
    F --> G{Are all transactions categorized correctly?}
    G -- No --> H[User navigates to the Configuration page]
    H --> I[User updates category mappings]
    I --> F
    G -- Yes --> J[User views financial overview]
```

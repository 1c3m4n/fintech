# Architecture

This document describes the architecture of the Personal Budget application.

## System Architecture

```mermaid
graph TD
    A[User] --> B(Web Browser)
    B --> C{Application}
    C --> D[Database]
```

## Components

- **Web Browser:** The user interacts with the application through a web browser.
- **Application:** The main application logic, built with Python and Streamlit.
- **Database:** A PostgreSQL database used to store all application data.

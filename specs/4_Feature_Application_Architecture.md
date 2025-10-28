# Feature: Application Architecture

## Description

This document outlines the overall architecture of the application, including its structure, data storage, and local development setup.

## Todos

- [ ] Create a main overview page.
- [ ] Create a page for importing bank and investment statements.
- [ ] Create a configuration page for managing categories and other settings.
- [x] Integrate a PostgreSQL database for data storage.
- [x] Create a `docker-compose.yml` file for managing the PostgreSQL service.

## Decisions

- **Application Structure:** The application will have a main overview page and separate pages for importing, configuration, and viewing different financial data.
- **Data Storage:** The application will use a PostgreSQL database to store all data, including transactions, categories, and net worth history.
- **Local Development:** A `docker-compose.yml` file will be used to manage the PostgreSQL service, to ensure a consistent and easy-to-manage local development environment.
- **Database Choice:** PostgreSQL.

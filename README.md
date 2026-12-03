# The Godfather I — Database Project

CMSC 4323 — Database Systems Final Project.  
A relational database modeled from *The Godfather I* Fandom wiki using MySQL and Python (SQLAlchemy).

## Project Files
- `ERD - Godfather.drawio.png` — Entity-Relationship Diagram with 12 normalized tables
- `models.py` — SQLAlchemy ORM models, `UNIQUE` and `CHECK` constraints, and `INDEX`
- `seed_data.py` — Populates all 12 tables with initial data (3+ rows per table)
- `schema_extras.sql` — Creates the SQL view (`character_family_view`) and stored procedure (`get_quotes_by_name`)
- `app.py` — Terminal menu for CRUD operations, multi-table `JOIN` query, `VIEW`, `STORED PROCEDURE`, and constraint/index checks
- `requirements.txt` — Python dependencies

## How to Run
1. Create a MySQL database named `godfather_wiki`:
   ```sql
   CREATE DATABASE godfather_wiki;
# Automated Customer Follow-up System

A Python-based automation system for managing customer follow-ups from a CSV file. The system calculates follow-up steps based on each lead's creation date, saves the processed records to SQLite, exports the results to CSV, and can send a summary notification to Telegram.

## Features

- Load lead data from `data/leads_followup.csv`
- Clean lead data by parsing dates, filling default values, and removing duplicate emails
- Calculate follow-up steps based on the number of days since `created_date`
- Generate personalized follow-up messages for each lead
- Save processed records to the SQLite database at `database/followup.db`
- Export processed follow-up data to `data/followup_export.csv`
- Send a follow-up summary to Telegram when bot credentials are configured

## Project Structure

```text
.
+-- config.py                  # File paths and Telegram credentials
+-- extractor.py               # Loads lead data from CSV
+-- followup_engine.py         # Cleans data and calculates follow-up steps
+-- loader.py                  # Creates SQLite database, saves records, and exports CSV
+-- main.py                    # Main entry point
+-- notifier.py                # Builds summaries and sends Telegram messages
+-- requirements.txt           # Python dependencies
+-- data/
|   +-- leads_followup.csv     # Input lead data
|   +-- followup_export.csv    # Exported follow-up data
+-- database/
    +-- followup.db            # SQLite database
```

## Requirements

- Python 3.x
- `pandas`
- `requests`

Install dependencies with:

```bash
pip install -r requirements.txt
```

## Input Data

The system reads lead data from:

```text
data/leads_followup.csv
```

The CSV file must include these columns:

```csv
lead_id,name,email,phone,interest,lead_status,created_date,last_contact_date,replied
```

Example:

```csv
lead_id,name,email,phone,interest,lead_status,created_date,last_contact_date,replied
1,Mina,mina@example.com,02055510001,Automation Bot,Hot,2026-05-10,2026-05-10,no
2,Anan,anan@example.com,02055510002,Website,Warm,2026-05-12,2026-05-12,no
```

Notes:

- `created_date` and `last_contact_date` should use a date format that `pandas.to_datetime` can parse, such as `YYYY-MM-DD`
- `replied` should be `yes` or `no`
- If `replied` is `yes`, the system stops follow-up for that lead
- `email` is treated as the unique value when saving records to the database

## Follow-up Rules

Follow-up steps are calculated from the number of days since `created_date`:

| Days passed | Follow-up step |
| --- | --- |
| 0 | Day 0 - Thank You Message |
| 1 | Day 1 - Send More Information |
| 3 | Day 3 - Check Interest |
| 5 | Day 5 - Special Offer |
| 7 or more | Day 7 - Sales Call Required |
| Other days | No Follow-up Today |

If a customer has already replied with `replied = yes`, the follow-up step is set to:

```text
Stopped - Customer Replied
```

## Telegram Configuration

Telegram settings are defined in `config.py`:

```python
BOT_TOKEN = "YOUR_BOT_TOKEN"
CHAT_ID = "YOUR_CHAT_ID"
```

Replace them with your real Telegram bot token and chat ID:

```python
BOT_TOKEN = "123456789:ABC..."
CHAT_ID = "123456789"
```

If these values are not configured, the system still runs normally and skips the Telegram notification step.

## Usage

Run the full workflow with:

```bash
python main.py
```

When the script runs successfully, it will:

1. Create the database and `followups` table if they do not already exist
2. Load leads from `data/leads_followup.csv`
3. Clean and process the lead data
4. Calculate the follow-up step and message for each lead
5. Save records to `database/followup.db`
6. Export results to `data/followup_export.csv`
7. Print a follow-up summary in the terminal
8. Send the summary to Telegram if credentials are configured

## Output

The exported CSV file is written to:

```text
data/followup_export.csv
```

Additional output columns include:

- `followup_step`
- `followup_message`
- `need_sales_call`

The SQLite database is stored at:

```text
database/followup.db
```

The main table is:

```text
followups
```

## Configuration

Input, database, and export paths can be changed in `config.py`:

```python
LEADS_FILE = "data/leads_followup.csv"
DATABASE_FILE = "database/followup.db"
EXPORT_FILE = "data/followup_export.csv"
```

## Development Notes

- `__pycache__/` contains Python cache files and does not need to be edited
- `database/followup.db` and `data/followup_export.csv` are generated or updated when the workflow runs
- To reset generated data, remove the database/export files and run `python main.py` again

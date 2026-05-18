from config import LEADS_FILE, BOT_TOKEN, CHAT_ID
from extractor import load_followup_leads
from followup_engine import clean_followup_data, process_followups
from loader import create_database, save_followups_to_database, export_followups_to_csv
from notifier import build_followup_summary, send_telegram_message


def main():
    print("Starting Automated Customer Follow-up System...")

    create_database()

    raw_data = load_followup_leads(LEADS_FILE)

    clean_data = clean_followup_data(raw_data)

    followup_data = process_followups(clean_data)

    save_followups_to_database(followup_data)

    export_followups_to_csv()

    message = build_followup_summary(followup_data)
    print("\n" + message)

    send_telegram_message(BOT_TOKEN, CHAT_ID, message)

    print("\nProcess completed successfully")


if __name__ == "__main__":
    main()
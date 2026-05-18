import requests


def build_followup_summary(df):
    """
    สร้างข้อความสรุป follow-up สำหรับทีมขาย
    """

    if df.empty:
        return "No follow-up data found."

    active_followups = df[
        (df["followup_step"] != "No Follow-up Today") &
        (df["followup_step"] != "Stopped - Customer Replied")
    ]

    sales_calls = df[df["need_sales_call"] == True]

    message = f"""
Customer Follow-up Summary

Total Leads: {len(df)}
Follow-ups Today: {len(active_followups)}
Sales Calls Required: {len(sales_calls)}
"""

    if not active_followups.empty:
        message += "\n\nFollow-ups to Send:\n"

        for _, row in active_followups.iterrows():
            message += f"""
- {row["name"]} ({row["lead_status"]})
  Step: {row["followup_step"]}
  Interest: {row["interest"]}
  Message: {row["followup_message"]}
"""

    if not sales_calls.empty:
        message += "\n\nSales Calls Required:\n"

        for _, row in sales_calls.iterrows():
            message += f"""
- {row["name"]}
  Phone: {row["phone"]}
  Interest: {row["interest"]}
"""

    return message.strip()


def send_telegram_message(bot_token, chat_id, message):
    """
    ส่งข้อความเข้า Telegram
    """

    if bot_token == "YOUR_BOT_TOKEN" or chat_id == "YOUR_CHAT_ID":
        print("Telegram config not set. Skipping notification.")
        return

    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"

    payload = {
        "chat_id": chat_id,
        "text": message
    }

    try:
        response = requests.post(url, data=payload, timeout=10)
        response.raise_for_status()
        print("Telegram notification sent successfully")

    except requests.exceptions.RequestException as error:
        print(f"Error sending Telegram message: {error}")
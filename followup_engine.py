import pandas as pd
from datetime import datetime


def clean_followup_data(df):
    """
    ทำความสะอาดข้อมูลก่อนคำนวณ follow-up
    """

    if df.empty:
        return df

    df = df.copy()

    df["created_date"] = pd.to_datetime(df["created_date"], errors="coerce")
    df["last_contact_date"] = pd.to_datetime(df["last_contact_date"], errors="coerce")

    df["lead_status"] = df["lead_status"].fillna("Cold")
    df["replied"] = df["replied"].fillna("no").str.lower()
    df["interest"] = df["interest"].fillna("Unknown")

    df = df.dropna(subset=["created_date"])
    df = df.drop_duplicates(subset=["email"])

    return df


def get_followup_step(days_passed):
    """
    เลือกขั้นตอน follow-up ตามจำนวนวันที่ผ่านไป
    """

    if days_passed == 0:
        return "Day 0 - Thank You Message"

    if days_passed == 1:
        return "Day 1 - Send More Information"

    if days_passed == 3:
        return "Day 3 - Check Interest"

    if days_passed == 5:
        return "Day 5 - Special Offer"

    if days_passed >= 7:
        return "Day 7 - Sales Call Required"

    return "No Follow-up Today"


def generate_followup_message(row, followup_step):
    """
    สร้างข้อความ follow-up เฉพาะบุคคล
    """

    name = row["name"]
    interest = row["interest"]

    if followup_step == "Day 0 - Thank You Message":
        return f"Hi {name}, thank you for your interest in {interest}. Our team will contact you soon."

    if followup_step == "Day 1 - Send More Information":
        return f"Hi {name}, here is more information about our {interest} service. Let us know if you have any questions."

    if followup_step == "Day 3 - Check Interest":
        return f"Hi {name}, are you still interested in {interest}? I would be happy to help you."

    if followup_step == "Day 5 - Special Offer":
        return f"Hi {name}, we have a special offer for {interest}. Please reply if you would like more details."

    if followup_step == "Day 7 - Sales Call Required":
        return f"Hi {name}, our sales team will follow up with you regarding {interest}."

    return ""


def process_followups(df):
    """
    คำนวณ follow-up ทั้งหมด
    """

    if df.empty:
        return df

    df = df.copy()

    today = datetime.now().date()

    followup_steps = []
    followup_messages = []
    need_sales_call = []

    for _, row in df.iterrows():
        if row["replied"] == "yes":
            followup_steps.append("Stopped - Customer Replied")
            followup_messages.append("")
            need_sales_call.append(False)
            continue

        created_date = row["created_date"].date()
        days_passed = (today - created_date).days

        followup_step = get_followup_step(days_passed)
        message = generate_followup_message(row, followup_step)

        followup_steps.append(followup_step)
        followup_messages.append(message)
        need_sales_call.append(followup_step == "Day 7 - Sales Call Required")

    df["followup_step"] = followup_steps
    df["followup_message"] = followup_messages
    df["need_sales_call"] = need_sales_call

    print("Follow-up data processed successfully")

    return df
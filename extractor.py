import pandas as pd


def load_followup_leads(file_path):
    """
    อ่านข้อมูลลูกค้าจาก CSV
    """

    try:
        df = pd.read_csv(file_path)
        print("Follow-up leads loaded successfully")
        return df

    except FileNotFoundError:
        print(f"File not found: {file_path}")
        return pd.DataFrame()

    except Exception as error:
        print(f"Error loading follow-up leads: {error}")
        return pd.DataFrame()
import pandas as pd
from db01_connect import get_connection

try:
    # =========================
    # 1. READ CSV
    # =========================
    df = pd.read_csv("data/final/bank_final.csv")

    # =========================
    # 2. COLUMNS (theo CSV gốc)
    # =========================
    columns = [
        "age", "job", "marital", "education", "default",
        "housing", "loan", "contact", "month", "day_of_week",
        "duration", "campaign", "pdays", "previous", "poutcome",
        "emp_var_rate", "cons_price_idx", "cons_conf_idx",
        "euribor3m", "nr_employed", "age_group", "customer_type",
        "contacted_before", "total_contacts", "long_call_flag",
        "loan_status", "y"
    ]

    # =========================
    # 3. VALIDATE COLUMNS
    # =========================
    missing_cols = [c for c in columns if c not in df.columns]
    if missing_cols:
        raise Exception(f"CSV thiếu cột: {missing_cols}")

    df = df[columns]

    # =========================
    # 4. CLEAN DATA
    # =========================
    df = df.where(pd.notnull(df), None)

    # target column
    df["y"] = df["y"].astype(str).str.lower().str.strip()

    # =========================
    # 5. CONNECT DB
    # =========================
    conn = get_connection("BANK_MARKETING")
    cursor = conn.cursor()
    cursor.fast_executemany = True

    # =========================
    # 6. PREPARE DATA
    # =========================
    data = [tuple(row) for row in df.to_numpy()]
    placeholders = ",".join(["?"] * len(columns))

    # =========================
    # 7. FIXED SQL (IMPORTANT: [default])
    # =========================
    sql = f"""
    INSERT INTO Staging_Data (
        age, job, marital, education, [default],
        housing, loan, contact, [month], day_of_week,
        duration, campaign, pdays, previous, poutcome,
        emp_var_rate, cons_price_idx, cons_conf_idx,
        euribor3m, nr_employed, age_group, customer_type,
        contacted_before, total_contacts, long_call_flag,
        loan_status, y
    )
    VALUES ({placeholders})
    """

    # =========================
    # 8. EXECUTE INSERT
    # =========================
    cursor.executemany(sql, data)
    conn.commit()

    print(f"✅ Load CSV thành công: {len(df)} rows")

except Exception as e:
    print("❌ Lỗi:", e)

finally:
    try:
        conn.close()
    except:
        pass
from db01_connect import get_connection

try:
    conn = get_connection("BANK_MARKETING")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO dbo.bank_marketing (
        age, job, marital, education, [default],
        housing, loan, contact, [month], day_of_week,
        duration, campaign, pdays, previous, poutcome,
        emp_var_rate, cons_price_idx, cons_conf_idx,
        euribor3m, nr_employed,
        age_group, customer_type,
        contacted_before, total_contacts,
        long_call_flag, loan_status, y
    )
    SELECT
        s.age, s.job, s.marital, s.education, s.[default],
        s.housing, s.loan, s.contact, s.[month], s.day_of_week,
        s.duration, s.campaign, s.pdays, s.previous, s.poutcome,
        s.emp_var_rate, s.cons_price_idx, s.cons_conf_idx,
        s.euribor3m, s.nr_employed,
        s.age_group, s.customer_type,
        s.contacted_before, s.total_contacts,
        s.long_call_flag, s.loan_status, s.y
    FROM dbo.Staging_Data s
    WHERE NOT EXISTS (
        SELECT 1
        FROM dbo.bank_marketing b
        WHERE b.age = s.age
          AND b.job = s.job
          AND b.marital = s.marital
          AND b.education = s.education
          AND b.[month] = s.[month]
          AND b.day_of_week = s.day_of_week
          AND b.duration = s.duration
          AND b.campaign = s.campaign
          AND b.y = s.y
    );
    """)

    conn.commit()

    print("Insert dữ liệu vào bank_marketing thành công (không duplicate)!")

except Exception as e:
    print("Lỗi:", e)

finally:
    try:
        conn.close()
    except:
        pass
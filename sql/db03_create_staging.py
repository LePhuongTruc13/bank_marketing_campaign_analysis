from db01_connect import get_connection

try:
    conn = get_connection("BANK_MARKETING")
    cursor = conn.cursor()

    cursor.execute("""
    IF NOT EXISTS (
        SELECT * 
        FROM INFORMATION_SCHEMA.TABLES 
        WHERE TABLE_SCHEMA = 'dbo'
        AND TABLE_NAME = 'Staging_Data'
    )
    BEGIN
        CREATE TABLE dbo.Staging_Data (
            age INT,
            job VARCHAR(50),
            marital VARCHAR(50),
            education VARCHAR(50),
            [default] VARCHAR(20),
            housing VARCHAR(20),
            loan VARCHAR(20),
            contact VARCHAR(20),
            [month] VARCHAR(20),
            day_of_week VARCHAR(20),
            duration INT,
            campaign INT,
            pdays INT,
            previous INT,
            poutcome VARCHAR(30),

            emp_var_rate FLOAT,
            cons_price_idx FLOAT,
            cons_conf_idx FLOAT,
            euribor3m FLOAT,
            nr_employed FLOAT,

            age_group VARCHAR(20),
            customer_type VARCHAR(50),
            contacted_before VARCHAR(10),
            total_contacts INT,
            long_call_flag VARCHAR(10),
            loan_status VARCHAR(50),

            y VARCHAR(10)
        )
        PRINT 'Tạo bảng thành công'
    END
    ELSE
    BEGIN
        PRINT 'Bảng đã tồn tại'
    END
    """)

    conn.commit()
    print("Script chạy xong!")

except Exception as e:
    print("Lỗi:", e)

finally:
    if conn:
        conn.close()
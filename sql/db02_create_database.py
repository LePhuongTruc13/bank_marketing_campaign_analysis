from db01_connect import get_connection

try:
    conn = get_connection("master")
    conn.autocommit = True
    cursor = conn.cursor()

    # Kiểm tra database đã tồn tại chưa
    cursor.execute("SELECT name FROM sys.databases WHERE name='BANK_MARKETING'")
    result = cursor.fetchone()

    if result:
        print("Database đã tồn tại!")
    else:
        cursor.execute("CREATE DATABASE BANK_MARKETING")
        print("Tạo database thành công!")

except Exception as e:
    print("Lỗi khi tạo database!")
    print("Chi tiết:", e)

finally:
    if conn:
        conn.close()
import pyodbc

def get_connection(database="master"):
    try:
        conn = pyodbc.connect(
            "DRIVER={ODBC Driver 17 for SQL Server};"
            "SERVER=TRUC-HAPPY\TRUCLE;"
            f"DATABASE={database};"
            "UID=sa;"
            "PWD=123456"
        )
        print("Kết nối thành công!")
        return conn

    except Exception as e:
        print("Kết nối thất bại!")
        print("Lỗi:", e)
        return None

if __name__ == "__main__":
    get_connection()
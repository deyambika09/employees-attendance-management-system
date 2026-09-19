import mysql.connector

ports = [3306, 3308]

for port in ports:
    try:
        conn = mysql.connector.connect(
            host="localhost",
            port=port,
            user="root",
            password=""
        )

        if conn.is_connected():
            print(f"✅ Connected successfully on Port {port}")

            cursor = conn.cursor()
            cursor.execute("SELECT VERSION();")
            print("MySQL Version:", cursor.fetchone()[0])

            cursor.close()
            conn.close()

            break

    except mysql.connector.Error as err:
        print(f"❌ Could not connect on Port {port}")
        print(err)

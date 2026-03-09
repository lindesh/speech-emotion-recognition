import mysql.connector

try:
    mydb = mysql.connector.connect(
      host="localhost",
      user="root",
      password="@Lindesh2004@",
      database="emotion_recognition"
    )
    cursor = mydb.cursor()
    cursor.execute("SELECT * FROM register WHERE email='agent@example.com'")
    results = cursor.fetchall()
    
    if len(results) > 0:
        print("SUCCESS! Found the user in the database:")
        for r in results:
            print(r)
    else:
        print("FAILED: User not found in the database.")
except Exception as e:
    print("Error:", e)

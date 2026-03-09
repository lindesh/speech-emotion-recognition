import mysql.connector

try:
    mydb = mysql.connector.connect(
      host="localhost",
      user="root",
      password="@Lindesh2004@"
    )
    cursor = mydb.cursor()
    cursor.execute("SHOW DATABASES")
    print("DATABASES_LIST:")
    for db in cursor:
        print(db[0])
except Exception as e:
    print("Error:", e)

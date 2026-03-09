import mysql.connector

try:
    print("Connecting to MySQL...")
    mydb = mysql.connector.connect(
      host="localhost",
      user="root",
      password="@Lindesh2004@"
    )
    cursor = mydb.cursor()

    print("Running db.sql scripts...")
    # Drop Database if exists
    cursor.execute("DROP DATABASE IF EXISTS emotion_recognition")
    print("✅ Dropped existing database if any.")

    # Create new Database
    cursor.execute("CREATE DATABASE emotion_recognition")
    print("✅ Created database 'emotion_recognition'.")

    # Use the database
    cursor.execute("USE emotion_recognition")
    print("✅ Switched to database 'emotion_recognition'.")

    # Create table
    create_table_query = """
    CREATE TABLE register (
        id INT PRIMARY KEY AUTO_INCREMENT, 
        name VARCHAR(225), 
        email VARCHAR(225), 
        pwd VARCHAR(225),
        cpwd VARCHAR(225)
    )
    """
    cursor.execute(create_table_query)
    print("✅ Created table 'register'.")

    mydb.commit()
    print("\n🎉 Database setup completed successfully!")

except Exception as e:
    print("Error:", e)
finally:
    if 'cursor' in locals() and cursor is not None:
        cursor.close()
    if 'mydb' in locals() and mydb.is_connected():
        mydb.close()

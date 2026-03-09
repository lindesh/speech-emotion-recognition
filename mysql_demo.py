import mysql.connector

try:
    # Step 1: Connect to MySQL server
    print("Step 1: Connecting to MySQL server...")
    mydb = mysql.connector.connect(
      host="localhost",
      user="root",
      password="@Lindesh2004@"
    )

    cursor = mydb.cursor()
    print("✅ Connected to MySQL successfully!")

    # Step 2: Create a Database
    print("\nStep 2: Creating database 'my_first_database'...")
    cursor.execute("CREATE DATABASE IF NOT EXISTS my_first_database")
    print("✅ Database created (or already exists)!")

    # Step 3: Switch to the particular Database
    print("\nStep 3: Switching to 'my_first_database'...")
    cursor.execute("USE my_first_database")
    print("✅ Switched database successfully!")

    # Step 4: Create a Table
    print("\nStep 4: Creating table 'students'...")
    cursor.execute("""
      CREATE TABLE IF NOT EXISTS students (
        id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(255),
        email VARCHAR(255)
      )
    """)
    print("✅ Table 'students' created (or already exists)!")

    # Step 5: Clean the table before inserting to avoid duplicates if run multiple times
    cursor.execute("TRUNCATE TABLE students")

    # Step 6: Insert Data
    print("\nStep 5: Inserting sample data into 'students'...")
    sql = "INSERT INTO students (name, email) VALUES (%s, %s)"
    val = [
        ("Alice Wonderland", "alice@example.com"),
        ("Bob Builder", "bob@example.com"),
        ("Charlie Chaplin", "charlie@example.com")
    ]
    cursor.executemany(sql, val)
    # Important: Commit the transaction
    mydb.commit()
    print(f"✅ {cursor.rowcount} records inserted.")

    # Step 7: Read Data
    print("\nStep 6: Reading data back from 'students' table...")
    cursor.execute("SELECT * FROM students")
    results = cursor.fetchall()
    
    print("-" * 50)
    print(f"{'ID':<5} | {'Name':<20} | {'Email':<20}")
    print("-" * 50)
    for row in results:
        print(f"{row[0]:<5} | {row[1]:<20} | {row[2]:<20}")
    print("-" * 50)

    print("\n🎉 Process completed successfully! You are now connected to MySQL and ready to use it!")

except mysql.connector.Error as err:
    print(f"Error: {err}")
finally:
    if 'cursor' in locals() and cursor is not None:
        cursor.close()
    if 'mydb' in locals() and mydb.is_connected():
        mydb.close()

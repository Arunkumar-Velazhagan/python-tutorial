import pymysql
connection = pymysql.connect(
    host="localhost",
    user="root",
    password="Arun@2005",
    database="kumar",
    cursorclass=pymysql.cursors.DictCursor
)

try:
    with connection.cursor() as cursor:
        # Create table
        create_query = """
        CREATE TABLE IF NOT EXISTS EMPLOYEES(
            ID INT AUTO_INCREMENT PRIMARY KEY,
            NAME VARCHAR(50),
            DEPARTMENT VARCHAR(100)
        );
        """
        cursor.execute(create_query)

        # Insert records
        insert_query = "INSERT INTO EMPLOYEES(NAME, DEPARTMENT) VALUES (%s, %s)"
        values = [("Arunkumar", "BCA"), ("Jagan", "B.Tech")]
        cursor.executemany(insert_query, values)

        # Commit changes
        connection.commit()

        # Fetch and display
        select_query = "SELECT * FROM EMPLOYEES"
        cursor.execute(select_query)
        result = cursor.fetchall()

        for row in result:
            print(row)

finally:
    connection.close()

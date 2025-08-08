"""import mysql.connector
mydb = mysql.connector.connect(host="localhost",user="root",password="")
print(mydb)
mycursor = mydb.cursor()
mycursor.execute("CREATE DATABASE students")
mycursor.execute("SHOW DATABASES")
for x in mycursor:
    print(x)
mycursor.execute("drop database test")
mydb = mysql.connector.connect(host="localhost",user="root",password="",database="students")
mycursor = mydb.cursor()
mycursor.execute("create table stu_table(id int auto_increment primary key, name varchar(50), age int)")
mycursor.execute("SHOW TABLES")
for x in mycursor:
    print(x)"""

import mysql.connector
from mysql.connector import Error

def create_connection(host_name, user_name, user_password, db_name=None):
    connection = None
    try:
        if db_name:
            connection = mysql.connector.connect(
                host=host_name,
                user=user_name,
                password=user_password,
                database=db_name
            )
        else:
            connection = mysql.connector.connect(
                host=host_name,
                user=user_name,
                password=user_password
            )
        print("Connection to MySQL DB successful")
    except Error as e:
        print(f"The error '{e}' occurred")
    return connection

# Connect to MySQL server
mydb = create_connection("localhost", "root", "")

if mydb:
    mycursor = mydb.cursor()
    try:
        # Create database
        mycursor.execute("CREATE DATABASE IF NOT EXISTS Authorized_user")
        print("Database 'Authorized_user' created successfully")

        # Show databases
        mycursor.execute("SHOW DATABASES")
        for x in mycursor:
            print(x)
        
        # Drop database 'test' if exists
        mycursor.execute("DROP DATABASE IF EXISTS test")
        print("Database 'test' dropped successfully")
    except Error as e:
        print(f"The error '{e}' occurred")

    # Connect to the 'students' database
    mydb = create_connection("localhost", "root", "", "Authorized_user")

    if mydb:
        mycursor = mydb.cursor()
        try:
            # Create table
            mycursor.execute("""
            CREATE TABLE IF NOT EXISTS my_table (
                id INT AUTO_INCREMENT PRIMARY KEY,
                Name VARCHAR(50),
                Age INT,
                Address VARCHAR(50)
            )""")
            print("Table 'my_table' created successfully")

            # Show tables
            mycursor.execute("SHOW TABLES")
            for x in mycursor:
                print(x)
        except Error as e:
            print(f"The error '{e}' occurred")

"""sql = "INSERT INTO my_table(id,name,age) values(%s,%s,%s)"
val = (1,"Madhurima",20)
mycursor.execute(sql,val)
mydb.commit()
print(mycursor.rowcount, "record inserted")
sql = "INSERT INTO stu_table(id,name,age) values(%s,5s,%s)"
val = [(2,"Jayanta",53),(3,"Suparna",45)]
mycursor.executemany(sql,val)
mydb.commit()
print(mycursor.rowcount, "record inserted")
mycursor.execute("select * from stu_table")
res = mycursor.fetchall()
for x in res:
    print(x)"""

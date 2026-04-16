import mysql.connector
conn = mysql.connector.connect(host='localhost', user='root', password='Sofiashree5070')
cursor = conn.cursor()

cursor.execute("SHOW VARIABLES LIKE 'datadir'")
datadir = cursor.fetchone()
print("Data Directory:", datadir[1])

cursor.execute("SHOW VARIABLES LIKE 'basedir'")
basedir = cursor.fetchone()
print("Base Directory:", basedir[1])

cursor.execute("SELECT @@version")
version = cursor.fetchone()
print("MySQL Version:", version[0])

cursor.execute("SHOW DATABASES")
dbs = cursor.fetchall()
print("\nAll Databases:")
for db in dbs:
    print(" -", db[0])

cursor.execute("USE student_managerment_db")
cursor.execute("SHOW TABLES")
tables = cursor.fetchall()
print("\nTables in student_managerment_db:")
for t in tables:
    print(" -", t[0])

conn.close()

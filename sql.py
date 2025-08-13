import sqlite3

##Connect to sqlite
conn = sqlite3.connect('student.db')

##Create a cursor object t insert/retrieve the record, create the table, retrieve results
cursor = conn.cursor()

##create the table
table_info="""
Create table STUDENT(NAME VARCHAR(25),CLASS VARCHAR(25),
SECTION VARCHAR(25),MARKS INT);

"""
#In the above query it will create a table name student with 4 columns NAME,CLASS,SECTION,MARKS

##for creating the table we will use cursor object
cursor.execute(table_info)

##Insert some more records

cursor.execute('''Insert Into STUDENT values('Krish','Data Science','A',90)''')
cursor.execute('''Insert Into STUDENT values('Sudhanshu','Data Science','B',100)''')
cursor.execute('''Insert Into STUDENT values('Darius','Data Science','A',86)''')
cursor.execute('''Insert Into STUDENT values('Vikash','DEVOPS','A',50)''')
cursor.execute('''Insert Into STUDENT values('Dipesh','DEVOPS','A',35)''')

##display all the records
print("The inserted records are:")

data=cursor.execute("""Select * from STUDENT""")
for row in data:
    print(row)

##close the connection
conn.commit()
conn.close()

import sqlite3
import os

os.chdir('modules/DataCollection')

# Open a database file (it will be created if it doesn't exist)
dbase = sqlite3.connect('MaterialData.db')
cursor = dbase.cursor()


# Function to read data
def read_data():
    data = cursor.execute('''SELECT * FROM MaterialProperties ORDER BY id''')
    for record in data:
        print(f'ID: {record[0]}')
        print(f'NAME: {record[1]}')
        print(f'DIVISION: {record[2]}')
        print(f'STARS: {record[3]}\n')

# Function to check data
def check_data():
    data = cursor.execute('''SELECT NAME FROM employee_records WHERE ID = 5''')
    result = data.fetchall()
    if not result:
        print('Does not exist')
    else:
        print(f'Name: {result[0][0]}')

# Function to update a record
def update_record():
    cursor.execute('''UPDATE employee_records SET STARS = 3 WHERE ID = 6''')
    dbase.commit()
    print('Updated')

# Uncomment the functions below to test
read_data()
# check_data()
# update_record()

# Close the database connection
dbase.close()

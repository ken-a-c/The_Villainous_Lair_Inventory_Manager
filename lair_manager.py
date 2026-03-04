import mysql.connector


db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="rootpass",
    database="evil_lair"
)

cursor = db.cursor()

while True:
    print("\n1 Add Minion")
    print("2 Exit")

    choice = input("Choose: ")

    if choice == "1":
        name = input("Name: ")
        specialty = input("Specialty: ")
        salary = input("Salary: ")

        if salary.isdigit():
            sql = "INSERT INTO minions (name, specialty, salary) VALUES (%s, %s, %s)"
            cursor.execute(sql, (name, specialty, int(salary)))
            db.commit()
            print("Minion has been added!")
        else:
            print("Salary has to be a number.")

    elif choice == "2":
        print("bye bye")
        break

    else:
        print("No Bueno Choice.")

cursor.close()
db.close()

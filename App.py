# 1. Divide Two Numbers (Handle ZeroDivisionError & ValueError)

try:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    result = num1 / num2
    print("Result:", result)

except ZeroDivisionError:
    print("Cannot divide by zero.")

except ValueError:
    print("Please enter valid numbers.")


# 2. Read File (Handle FileNotFoundError & PermissionError)

filename = input("Enter filename: ")

try:
    with open(filename, "r") as file:
        print(file.read())

except FileNotFoundError:
    print("File not found.")

except PermissionError:
    print("Permission denied.")


# 3. List Index Access

items = ["apple", "banana", "orange", "grapes"]

try:
    index = int(input("Enter index: "))
    print(items[index])

except IndexError:
    print("Invalid index.")

except ValueError:
    print("Enter a valid number.")


# 4. Read data.txt Line by Line

try:
    with open("data.txt", "r") as file:
        for line in file:
            print(line.strip())

except FileNotFoundError:
    print("File not found")

except Exception as e:
    print("Error:", e)


# 5. Append Data to log.txt

data = input("Enter data: ")

try:
    with open("log.txt", "a") as file:
        file.write(data + "\n")

    print("Data added successfully")

except PermissionError:
    print("Permission denied.")


# 6. Employee Records

name = input("Name: ")
department = input("Department: ")
salary = input("Salary: ")

with open("employees.txt", "a") as file:
    file.write(f"{name},{department},{salary}\n")

print("Employees List:")

with open("employees.txt", "r") as file:
    for line in file:
        print(line.strip())


# 7. Save Numbers Only

try:
    number = float(input("Enter a number: "))

    with open("numbers.txt", "a") as file:
        file.write(str(number) + "\n")

    print("Number saved.")

except ValueError:
    print("Invalid number.")


# 8. Student Marks Result Generator

try:
    marks_list = []

    with open("marks.txt", "r") as file:
        for line in file:
            try:
                name, marks = line.strip().split(",")
                marks = float(marks)
                marks_list.append(marks)

            except ValueError:
                continue

    if marks_list:
        print("Average:", sum(marks_list) / len(marks_list))
        print("Highest:", max(marks_list))
        print("Lowest:", min(marks_list))

except FileNotFoundError:
    print("marks.txt not found.")


# 9. Backup File

try:
    with open("source.txt", "r") as source:
        content = source.read()

    if not content:
        print("Nothing to backup")

    with open("backup.txt", "w") as backup:
        backup.write(content)

except FileNotFoundError:
    print("source.txt not found")

    open("backup.txt", "w").close()

except PermissionError:
    print("Permission denied.")


# 10. Transactions JSON

import json

total = 0

try:
    with open("transactions.json", "r") as file:
        transactions = json.load(file)

    for t in transactions:
        try:
            amount = float(t["amount"])

            if amount > 0:
                total += amount

        except:
            continue

    print("Total transferred:", total)

except Exception as e:
    print("Error:", e)


# 11. Banking System

import json

def load_accounts():
    try:
        with open("accounts.json", "r") as file:
            return json.load(file)
    except:
        return {}

def save_accounts(accounts):
    with open("accounts.json", "w") as file:
        json.dump(accounts, file, indent=4)

accounts = load_accounts()

accounts.setdefault("101", {"name": "Ali", "balance": 5000})
accounts.setdefault("102", {"name": "Ahmed", "balance": 3000})

amount = 1000

if accounts["101"]["balance"] >= amount:
    accounts["101"]["balance"] -= amount
    accounts["102"]["balance"] += amount

    save_accounts(accounts)

    with open("bank_log.txt", "a") as log:
        log.write("Transfer completed\n")

else:
    print("Insufficient balance")


# 12. User Management System

import json
import re

def load_users():
    try:
        with open("users.json", "r") as file:
            return json.load(file)
    except:
        return []

def save_users(users):
    with open("users.json", "w") as file:
        json.dump(users, file, indent=4)

users = load_users()

username = input("Username: ")
email = input("Email: ")

if not re.match(r"^[\w\.-]+@[\w\.-]+\.\w+$", email):
    print("Invalid email")

elif any(u["username"] == username or u["email"] == email for u in users):
    print("Duplicate user")

else:
    users.append({"username": username, "email": email})
    save_users(users)

    with open("audit.txt", "a") as log:
        log.write(f"Added {username}\n")


# 13. Patient Management System

import json

def add_patient(name, age, disease, status):
    if age < 0:
        raise ValueError("Invalid age")

    try:
        with open("patients.json", "r") as file:
            patients = json.load(file)

    except:
        patients = []

    patients.append({
        "name": name,
        "age": age,
        "disease": disease,
        "status": status
    })

    with open("patients.json", "w") as file:
        json.dump(patients, file, indent=4)

add_patient("Ali", 25, "Flu", "Recovering")

try:
    with open("patients.json", "r") as file:
        print(json.load(file))

except:
    print("Error reading file")


# 14. Library Fine Calculator

import json

def load_records():
    try:
        with open("library.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        print("File not found")
        return []

def calculate_fines(records):
    for r in records:
        try:
            days = int(r["days_late"])

            if 1 <= days <= 5:
                fine = days * 10
            elif 6 <= days <= 10:
                fine = days * 20
            else:
                fine = days * 50

            print(r["student_name"], "-", fine)

        except:
            continue

records = load_records()
calculate_fines(records)


# 15. Appointment Management System

import json
from datetime import datetime

def book_appointment(patient, doctor, date, status):
    try:
        datetime.strptime(date, "%Y-%m-%d")

    except ValueError:
        print("Invalid date")
        return

    try:
        with open("appointments.json", "r") as file:
            appointments = json.load(file)

    except:
        appointments = []

    for a in appointments:
        if a["patient_name"] == patient and a["date"] == date:
            print("Duplicate appointment")
            return

    appointments.append({
        "patient_name": patient,
        "doctor_name": doctor,
        "date": date,
        "status": status
    })

    with open("appointments.json", "w") as file:
        json.dump(appointments, file, indent=4)

def view_appointments():
    try:
        with open("appointments.json", "r") as file:
            print(json.load(file))
    except:
        print("No appointments")

book_appointment("Ali", "Dr Ahmed", "2026-06-01", "Pending")
view_appointments()


# 16. Job Application Management System

import json

def submit_application(name, skills, experience):
    if experience < 1:
        print("Rejected")
        return

    try:
        with open("applications.json", "r") as file:
            apps = json.load(file)

    except:
        apps = []

    apps.append({
        "name": name,
        "skills": skills,
        "experience_years": experience
    })

    with open("applications.json", "w") as file:
        json.dump(apps, file, indent=4)

def filter_candidates():
    try:
        with open("applications.json", "r") as file:
            apps = json.load(file)

        accepted = [a for a in apps if a["experience_years"] >= 1]

        with open("accepted_candidates.json", "w") as file:
            json.dump(accepted, file, indent=4)

        print(accepted)

    except:
        print("Error")

submit_application("Ali", "Python", 2)
filter_candidates()
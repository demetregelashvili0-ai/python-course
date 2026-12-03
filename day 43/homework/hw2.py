# შექმენით nested dictionary სახელად company, რომელშიც იქნება employee1, employee2 და employee3 ობიექტები.
#  თითოეულ თანამშრომელს შეუნახეთ name, age, salary და position. გამოიტანეთ ტერმინალში თითოეული თანამშრომლის ინფორმაცია for ციკლის გამოყენებით.

company = {
    "employee1": {"name": "Demetre", "age": 16, "salary": 2000, "position": "Manager"},
    "employee2": {"name": "Giorgi", "age": 20, "salary": 1500, "position": "Programmer"},
    "employee3": {"name": "Nika", "age": 25, "salary": 2500, "position": "Designer"}
}

for i in company:
    print(company[i])
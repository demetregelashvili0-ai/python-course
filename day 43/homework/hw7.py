# შექმენით nested dictionary სახელად university, რომელშიც იქნება faculty1, faculty2 და faculty3 ობიექტები. თითოეულ ფაკულტეტს უნდა ჰქონდეს სახელი, სტუდენტების რაოდენობა 
# და მიმართულებები (directions).
#  შეცვალეთ მეორე ფაკულტეტის სტუდენტების რაოდენობა და დაამატეთ ახალი მიმართულება პირველ ფაკულტეტზე. გამოიტანეთ ყველა ინფორმაცია ჩაშენებული for ციკლების გამოყენებით.
university = {
    "faculty1": {"name": "IT", "students": 200, "directions": ["Python", "HTML"]},
    "faculty2": {"name": "Business", "students": 150, "directions": ["Finance", "Marketing"]},
    "faculty3": {"name": "Medicine", "students": 300, "directions": ["Surgery", "Dentistry"]}
}

university["faculty2"]["students"] = 250
university["faculty1"]["directions"].append("Java")

for x in university:
    for y in university[x]:
        print(y, university[x][y])
# შექმენით nested dictionary სახელად library, რომელშიც შეინახავთ 3 განყოფილებას: fiction, science და history.
#  თითოეულ განყოფილებაში შეინახეთ მინიმუმ 2 წიგნი, ხოლო თითოეულ წიგნს ჰქონდეს ავტორი და გვერდების რაოდენობა.
#  დაამატეთ ახალი წიგნი science განყოფილებაში, შეცვალეთ ერთ-ერთი წიგნის ავტორი და for ციკლების გამოყენებით გამოიტანეთ ყველა წიგნის ინფორმაცია.
library = {
    "fiction": {
        "Book1": {"author": "Nika", "pages": 200},
        "Book2": {"author": "Gio", "pages": 150}
    },
    "science": {
        "Book3": {"author": "Ana", "pages": 300},
        "Book4": {"author": "Luka", "pages": 250}
    },
    "history": {
        "Book5": {"author": "Dato", "pages": 180},
        "Book6": {"author": "Mari", "pages": 220}
    }
}

library["science"]["Book7"] = {"author": "Demetre", "pages": 350}
library["fiction"]["Book1"]["author"] = "Giorgi"

for x in library:
    for y in library[x]:
        print(library[x][y])
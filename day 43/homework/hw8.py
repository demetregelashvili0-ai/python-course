#8. შექმენით nested list სახელად orders, რომელშიც შეინახავთ 4 შეკვეთის ინფორმაციას. თითოეულ შეკვეთას უნდა ჰქონდეს შეკვეთის ID, მომხმარებლის სახელი და 3 პროდუქტი. 
# შეცვალეთ პირველი შეკვეთის მომხმარებლის სახელი, მეორე შეკვეთაში შეცვალეთ ერთი პროდუქტი და მეოთხე შეკვეთაში დაამატეთ ახალი პროდუქტი. 
# გამოიტანეთ ყველა შეკვეთა ციკლების გამოყენებით.
orders = [
    [1, "Nika", ["Phone", "Mouse", "Keyboard"]],
    [2, "Gio", ["Laptop", "Monitor", "Mouse"]],
    [3, "Luka", ["TV", "Phone", "Headphones"]],
    [4, "Ana", ["Tablet", "Charger", "Case"]]
]

orders[0][1] = "Demetre"
orders[1][2][0] = "Computer"
orders[3][2].append("Mouse")

for order in orders:
    print(order)
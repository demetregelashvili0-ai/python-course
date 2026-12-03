#6. შექმენით nested list სახელად teams, რომელშიც შეინახავთ 3 გუნდის სახელს და თითოეულ გუნდში 4 მოთამაშის სახელს.
# დაამატეთ ერთი მოთამაშე მეორე გუნდში, წაშალეთ ერთი მოთამაშე მესამე გუნდიდან და გამოიტანეთ ყველა გუნდის შემადგენლობა for ციკლების გამოყენებით.
teams = [
    ["Team A", ["Nika", "Gio", "Luka", "Dato"]],
    ["Team B", ["Ana", "Mari", "Saba", "Demetre"]],
    ["Team C", ["Beka", "Tornike", "Lile", "Giga"]]
]

teams[1][1].append("Irakli")
teams[2][1].pop(0)

for i in range(len(teams)):
    print(teams[i][0])

    for j in range(len(teams[i][1])):
        print(teams[i][1][j])
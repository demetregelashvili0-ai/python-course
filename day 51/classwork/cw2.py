#2. შექმენით ფუნქცია, რომელსაც გადაეცემა სახელების სია. ფუნქციამ უნდა გამოიტანოს მხოლოდ ის სახელები, რომელთა სიგრძეც 5 სიმბოლოზე მეტია.
def print_names(names):
    for name in names:
        if len(name) > 5:
            print(name)

print_names(["Giorgi", "Ana", "Demetre", "Nika", "Aleqsandre"])
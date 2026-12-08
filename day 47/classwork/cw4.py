#შექმენით ფუნქცია სახელად check_age, რომელსაც გადაეცემა მომხმარებლის ასაკი. თუ ასაკი 18 ან მეტია, ფუნქციამ დააბრუნოს "Adult", სხვა შემთხვევაში დააბრუნოს "Minor".
def check_age(age):
    if age >= 18:
        return "Adult"
    else:
        return "Minor"
print(check_age(20))
print(check_age(15))  
#შექმენით ფუნქცია სახელად check_number, რომელსაც გადაეცემა ერთი რიცხვი. თუ რიცხვი დადებითია, ფუნქციამ დააბრუნოს ტექსტი "Positive", სხვა შემთხვევაში დააბრუნოს "Negative".
def check_number(number):
    if number > 0:
        return "Positive"
    else:
        return "Negative"

print(check_number(5))
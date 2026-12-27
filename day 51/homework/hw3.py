#3. შექმენით ფუნქცია, რომელსაც გადაეცემა რიცხვების სია. ფუნქციამ უნდა დაითვალოს რამდენი დადებითი და რამდენი უარყოფითი რიცხვია სიაში და ორივე რაოდენობა დააბრუნოს.
def count_numbers(lst):
    positive = 0
    negative = 0

    for i in lst:
        if i > 0:
            positive += 1
        elif i < 0:
            negative += 1

    return positive, negative

print(count_numbers([5, -2, 8, -4, 0, 3]))
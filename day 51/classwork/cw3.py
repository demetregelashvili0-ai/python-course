#3. შექმენით ფუნქცია, რომელსაც გადაეცემა რიცხვების სია. ფუნქციამ უნდა დაითვალოს და დააბრუნოს (return) სიაში არსებული ყველა რიცხვის ჯამი.
def sum_numbers(numbers):
    total = 0
    for number in numbers:
        total += number
    return total

print(sum_numbers([1, 2, 3, 4, 5]))